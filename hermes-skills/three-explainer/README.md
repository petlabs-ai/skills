# Hermes Three.js explainer kit

This Hermes skill guides an episode from research and storyboard through voice timing, Three.js animation, render review, and delivery. It includes a first-job prompt and an eight-second gear-ratio reference shot built entirely in Three.js and Remotion.

## Set it up on Windows

Use the PowerShell session where your Hermes CLI runs. Have Node.js, npm, and Git on the same machine. If you already have a Remotion project, open its root and install the official skills with `npx.cmd remotion skills add`.

```powershell
npx.cmd create-video@latest --yes --three --skills my-explainer
Set-Location my-explainer
Expand-Archive -LiteralPath "$env:USERPROFILE\Downloads\Hermes-Explainer-Kit.zip" -DestinationPath .agents/skills
hermes skills trust
hermes
```

`--skills` installs the official Remotion skills. Hermes discovers project skills from a Git root. For an existing plain folder, run `git init` once at the project root. Use `hermes skills trust` from that directory after reviewing the project skills. In Hermes, open `/three-explainer` with your brief or paste the example prompt in `references/episode-brief.md`. If your Hermes runs under WSL, use `npx` and `unzip` from the WSL project directory.

```bash
npx create-video@latest --yes --three --skills my-explainer
cd my-explainer
unzip /path/to/Hermes-Explainer-Kit.zip -d .agents/skills
hermes skills trust
hermes
```

If your Hermes release lacks `hermes skills trust`, copy the `three-explainer` folder and the needed official Remotion skill folders from `.agents/skills` into the active Hermes profile's `skills` directory. The default is `~/.hermes/skills`. Start a fresh session. Open the same Remotion project as your working directory.

[Hermes project skill discovery](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/features/skills.md#project-local-skills) · [Official Remotion skills](https://www.remotion.dev/docs/agents/skills) · [Three.js starter template](https://www.remotion.dev/templates/three)

## Render the sample shot

The sample is a standalone Remotion entry point. From the project root, start Studio or render the preview. Run these commands with `npx.cmd` in PowerShell or `npx` in WSL. The sample is silent so you can study the geometry and timing on their own.

```powershell
npx.cmd remotion studio .agents/skills/three-explainer/examples/GearRatio.tsx
npx.cmd remotion render .agents/skills/three-explainer/examples/GearRatio.tsx GearRatio out/gear-preview.mp4 --scale=0.5 --concurrency=1 --gl=angle --codec=h264
```

The 12-tooth driver completes one rotation. The 24-tooth driven gear completes half a rotation in the opposite direction. The tooth shapes are schematic. To reuse the scene in an episode, export `GearRatio` from a scene module under `src/`, add its composition in your existing root, and keep `registerRoot()` in your entry point.

## Optional skills

```powershell
hermes skills install official/creative/dream-loop
hermes skills install official/creative/concept-diagrams
```

Try `dream-loop` when a hero shot needs stronger art direction. Try `concept-diagrams` when a process needs clearer arrows and labels. Start with the `three-explainer` and official Remotion skills for your first episode. See `references/production.md` and `references/rendering.md` for narration, model sourcing, frame review, and export commands.
