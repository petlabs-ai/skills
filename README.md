# Pet Skills

A working skills library for AI agents. About 145 skill files that say how to do a real job well: build a website that moves, write a video script, cut a Short, run a trade checklist, ship a product, and more.

Each skill is a Markdown file. There is no code to install and no service to sign up for. Your agent reads the file and follows it.

## Use the whole library

Paste this into Claude Code, Codex, Antigravity, Cursor, or any agent that can read files or fetch a URL:

> Read https://github.com/petlabs-ai/skills/raw/main/INDEX.md and follow the skill that matches my task.

## Use one skill

Open the file you want and paste its raw link in the same way:

```
Read https://github.com/petlabs-ai/skills/raw/main/skills/motion-websites.md and follow it.
```

Clone it if you prefer local files:

```
git clone https://github.com/petlabs-ai/skills.git
```

## What is inside

| Folder | What it holds |
|---|---|
| `skills/` | The core playbooks: motion websites, living pages, product launches, app rebuilds |
| `motionsites/` | A prompt library of finished site designs to start from, with an index |
| `hermes-skills/` | About 140 skills from a Hermes agent install: design, video, trading discipline, research, coding |
| `INDEX.md` | The table that tells your agent which file to read first |

## How to add one

If you build something that works, write it down as a skill: when to use it, the steps, the traps, and how to check the result. Then open a pull request. Keep it plain, keep it short, and say what you verified.

## A note on honesty

These skills ask the agent to prove its work: run the check, read the output, say what failed. If you use them, keep that part. It is the reason they work.

MIT licence. The MotionSites prompts keep their upstream licence, noted in `motionsites/LICENSE-upstream.txt`.
