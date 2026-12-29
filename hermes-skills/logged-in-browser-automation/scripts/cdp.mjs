// Minimal Chrome DevTools Protocol driver (Node 22+ built-in WebSocket + fetch).
// Usage:
//   node cdp.mjs navigate <url>
//   node cdp.mjs eval <js-expression>
//   node cdp.mjs run <path-to-json>   // [{nav: url}, {eval: js}, {wait: ms}, ...]
//   node cdp.mjs newtab <url>
//   node cdp.mjs tabs
// Page state persists in Chrome between invocations.

const HTTP = 'http://127.0.0.1:9222';

async function listTargets() {
  const r = await fetch(`${HTTP}/json/list`);
  return r.json();
}

async function newTab(url) {
  const r = await fetch(`${HTTP}/json/new?${encodeURIComponent(url)}`, { method: 'PUT' });
  return r.json();
}

function connect(wsUrl) {
  return new Promise((resolve, reject) => {
    const ws = new WebSocket(wsUrl);
    let id = 0;
    const pending = new Map();
    ws.onmessage = (ev) => {
      let msg;
      try { msg = JSON.parse(ev.data); } catch { return; }
      if (msg.id && pending.has(msg.id)) {
        const p = pending.get(msg.id);
        pending.delete(msg.id);
        if (msg.error) p.reject(new Error(JSON.stringify(msg.error)));
        else p.resolve(msg.result);
      }
    };
    ws.onerror = () => reject(new Error('ws error'));
    ws.onopen = () => resolve({
      send: (method, params = {}) => new Promise((res, rej) => {
        const mid = ++id;
        pending.set(mid, { resolve: res, reject: rej });
        ws.send(JSON.stringify({ id: mid, method, params }));
      }),
      close: () => ws.close(),
    });
  });
}

async function pageTarget() {
  const ts = await listTargets();
  const pages = ts.filter(t => t.type === 'page' && !t.url.startsWith('chrome://') && !t.url.startsWith('devtools://'));
  if (pages.length) return pages[0];
  return newTab('about:blank');
}

async function evalJs(client, expression, awaitPromise = true) {
  const r = await client.send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise });
  if (r.exceptionDetails) {
    return { __error: r.exceptionDetails.exception?.description || JSON.stringify(r.exceptionDetails) };
  }
  return r.result?.value;
}

const sleep = (ms) => new Promise(r => setTimeout(r, ms));

async function waitForLoad(client, timeout = 20000) {
  const start = Date.now();
  while (Date.now() - start < timeout) {
    const state = await evalJs(client, 'document.readyState', false);
    if (state === 'complete' || state === 'interactive') {
      await sleep(1200);
      return true;
    }
    await sleep(400);
  }
  return false;
}

async function main() {
  const [,, cmd, arg] = process.argv;
  if (!cmd) { console.log('no command'); process.exit(1); }

  if (cmd === 'tabs') {
    const ts = await listTargets();
    console.log(JSON.stringify(ts.map(t => ({ type: t.type, title: t.title, url: t.url })), null, 2));
    return;
  }

  const target = await pageTarget();
  const client = await connect(target.webSocketDebuggerUrl);
  await client.send('Page.enable');
  await client.send('Runtime.enable');

  try {
    if (cmd === 'newtab') {
      const t = await newTab(arg || 'about:blank');
      console.log(JSON.stringify({ created: t.id, url: t.url }));
      return;
    }
    if (cmd === 'navigate') {
      await client.send('Page.navigate', { url: arg });
      await waitForLoad(client);
      console.log(JSON.stringify({ url: await evalJs(client, 'location.href', false), title: await evalJs(client, 'document.title', false) }));
      return;
    }
    if (cmd === 'eval') {
      const out = await evalJs(client, arg);
      console.log(typeof out === 'string' ? out : JSON.stringify(out, null, 2));
      return;
    }
    if (cmd === 'run') {
      const fs = await import('node:fs');
      const steps = JSON.parse(fs.readFileSync(arg, 'utf8'));
      const results = [];
      for (const step of steps) {
        if (step.nav) {
          await client.send('Page.navigate', { url: step.nav });
          await waitForLoad(client);
          results.push({ nav: step.nav, ok: true });
        } else if (step.wait) {
          await sleep(step.wait);
          results.push({ wait: step.wait });
        } else if (step.eval) {
          results.push({ eval: await evalJs(client, step.eval) });
        }
      }
      console.log(JSON.stringify(results, null, 2));
      return;
    }
    console.log('unknown command: ' + cmd);
  } finally {
    client.close();
  }
}

main().catch(e => { console.error('ERR', e.message); process.exit(1); });
