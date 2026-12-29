# Mirrors and proxies that work from this host

Reachability changes — re-test before relying on an entry:

```bash
curl -4 -q -sS --ssl-no-revoke -o /dev/null -w "%{http_code}\n" --max-time 15 "<url>"
```

| Need | URL | Notes |
|---|---|---|
| Go modules | `https://proxy.golang.org` | Serves `.info` / `.mod` / `.zip` directly (200, no redirect). Go's default `GOPROXY`. |
| Go toolchain zip | `https://mirrors.aliyun.com/golang/go<ver>.windows-amd64.zip` | Official zip, exact `Content-Length`. `proxy.golang.org`'s toolchain zip 302s to an unreachable bucket. |
| Go toolchain (alt) | `https://goproxy.cn/golang.org/toolchain/@v/v0.0.1-go<ver>.windows-amd64.zip` | Module-form packaging; extracts with a top-level directory prefix. |
| npm packages | `https://registry.npmjs.org` | Works from Node/npm. curl needs `--ssl-no-revoke`. |
| npm mirror | `https://registry.npmmirror.com` | |
| Playwright driver | `https://registry.npmmirror.com/-/binary/playwright` | Redirects to `cdn.npmmirror.com/binaries/playwright/...`. The default hosts (`playwright.azureedge.net`, `cdn.playwright.dev`) 404 for driver builds — set `PLAYWRIGHT_DOWNLOAD_HOST` to the npmmirror. |
| Generic file mirror | `https://mirrors.aliyun.com` | |

## Range behaviour

`dl.google.com`, `mirrors.aliyun.com` and `cdn.npmmirror.com` all honour a Range
START but ignore the END. Request `-r <start>-` and cut with `head -c <n>`;
never `-r <start>,<end>`.

## Packaging note

A `.zip` from a mirror and the `.msi` from the same project are different
artifacts — prefer the zip when a portable, no-UAC install is wanted.
