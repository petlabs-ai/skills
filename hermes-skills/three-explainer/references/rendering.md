# Three.js in a Remotion render

## Frame timing and assets

- Use `@remotion/three`'s `<ThreeCanvas width={width} height={height}>`. Use `useCurrentFrame()` for poses, camera, procedural motion, and uniform values. Use scene-local frames inside Remotion `<Sequence>` and `useVideoConfig().fps` when converting seconds. Put regular overlays outside the canvas. Use `layout="none"` for sequences inside it.
- Test seeking to the same frame from different positions. Animation clocks, free-running controls, browser CSS animations, and accumulated delta time can make a frame depend on its render order. Drive an imported animation by an absolute time such as `mixer.setTime(frame / fps)` when the mixer is set up for that clip. Use Remotion's seeded `random()` when the scene needs reproducible variation.
- Match all `remotion` and `@remotion/*` versions. Use the template's React and Fiber pair. React 19 pairs with R3F v9 on the stable WebGL path. Keep the lockfile and the final render settings.
- Store models, maps, fonts, textures, and audio in the project. Use `staticFile()` for assets in `public/` and the appropriate Remotion asset-loading pattern to defer capture until async assets are ready. Check a still in the final renderer after adding a shader or GLB. Reuse geometries and materials and instance repeated meshes when that reduces draw calls.

[Remotion and Three.js](https://www.remotion.dev/docs/three) · [R3F performance](https://r3f.docs.pmnd.rs/advanced/scaling-performance) · [Three.js animation mixer](https://threejs.org/docs/pages/AnimationMixer.html) · [Remotion seeded random](https://www.remotion.dev/docs/random)

## Preview and export

Use the Remotion Studio to make timing edits. Run headless stills so you can check frames from the actual export path. Replace `src/index.ts` and `MyExplainer` with your project's entry point and composition ID. This example assumes a 1920×1080, 30 fps composition and samples the first 150 frames.

```powershell
npx remotion still src/index.ts MyExplainer out/hero.png --frame=90 --gl=angle
npx remotion render src/index.ts MyExplainer out/preview.mp4 --frames=0-149 --scale=0.5 --concurrency=1 --gl=angle --codec=h264
npx remotion render src/index.ts MyExplainer out/final.mp4 --concurrency=2 --gl=angle --codec=h264
ffprobe -v error -show_entries 'format=duration:stream=codec_name,width,height,r_frame_rate' -of json out/final.mp4
```

Start your concurrency test at 1 on a laptop. Compare the same shot at 2 and choose based on time and memory. Use `npx remotion gpu` to inspect the renderer. For WebGL, `angle` is the documented desktop choice, `swangle` is the software fallback, and `angle-egl` is recommended on a compatible cloud GPU host. With programmatic rendering, pass the matching `chromiumOptions.gl` to the rendering APIs. When a remote machine does the work, keep the package lock, asset paths, and dependencies matched.

Use per-shot PNGs for accurate review. To combine six numbered PNGs in `out/review/` into one contact sheet, install FFmpeg and run:

```powershell
ffmpeg -framerate 1 -start_number 1 -i 'out/review/shot-%02d.png' -vf 'scale=480:-2,tile=3x2:padding=8:margin=8:color=0x0b1425' -frames:v 1 -update 1 out/contact-sheet.png
```

Record the frame or timestamp for each tile. Review the motion clip as well so a visually clean contact sheet does not conceal flicker or a late cut.

[Render options](https://www.remotion.dev/docs/cli/render) · [GPU options](https://www.remotion.dev/docs/gl-options) · [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html)

## Asset and speech options

| Tool | Where it helps |
| --- | --- |
| [Poly Haven](https://polyhaven.com/license) | CC0 environment lighting, textures, and models. Download the selected assets locally. |
| [glTF Transform](https://gltf-transform.dev/cli) | Inspect model size and complexity and optimize a GLB. Test the optimized output in a real frame. |
| [Remotion Elements](https://www.remotion.dev/elements) | Reusable captions, lower thirds, and labels when their style fits the episode. |
| [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) | Optional local speech generation. Review how the chosen voice handles technical vocabulary. |
| [Remotion Whisper CLI](https://www.remotion.dev/docs/cli/whisper/transcribe) | Generate timestamps from the final voice track. Review timing and spelling against the script. |
