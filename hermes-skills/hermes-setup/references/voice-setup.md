# STT & TTS Setup (Voice) for Hermes

Install and configure speech-to-text (STT) and text-to-speech (TTS) for Hermes Agent. Covers local STT via faster-whisper, cloud and local TTS options, shared model cache, and voice selection.

## When to Use

Setting up voice for Hermes on any platform — first-time STT/TTS install, adding a new TTS provider, switching STT model size, configuring a shared model cache.

## STT — faster-whisper (local, free)

### Install

The Hermes venv does not ship pip by default. Install pip first, then faster-whisper:

```bash
# Hermes venv Python (git install path)
HERMES_PYTHON="$HOME/.hermes/hermes-agent/venv/Scripts/python.exe"

# Step 1: bootstrap pip into the venv (one-time)
"$HERMES_PYTHON" -m ensurepip --upgrade

# Step 2: install STT engine
"$HERMES_PYTHON" -m pip install faster-whisper ctranslate2
```

**Verify:**

```bash
"$HERMES_PYTHON" -c "import faster_whisper; print(faster_whisper.__version__); import ctranslate2; print(ctranslate2.__version__)"
```

### Shared Model Cache (recommended)

Set `HF_HOME` so any tool that uses HuggingFace (faster-whisper, transformers, etc.) downloads models to the same place — no double downloads:

```bash
# Windows (permanent, user-level)
powershell -Command "[Environment]::SetEnvironmentVariable('HF_HOME', 'C:\\Users\\<user>\\.huggingface', 'User')"

# Linux/macOS
# export HF_HOME="$HOME/.huggingface"  # add to shell profile
```

After setting `HF_HOME`, the first time any program creates a `WhisperModel`, the model downloads to `$HF_HOME/hub/` and every other program sees it there.

### Download the Model

Models download automatically on first use. To pre-download and verify before first voice session, run as a background process:

```bash
HERMES_PYTHON="$HOME/.hermes/hermes-agent/venv/Scripts/python.exe"
HF_HOME="$HOME/.huggingface" "$HERMES_PYTHON" -c "
from faster_whisper import WhisperModel
model = WhisperModel('base', device='cpu', compute_type='int8')
print('Model ready')
"
```

**Model size decision (triage hardware first):**

| Model | Size | Needs | Best for |
|-------|------|-------|----------|
| **tiny** | ~75MB | Minimal RAM/CPU | Lowest resource, fast, basic accuracy |
| **base** | ~140MB | ~500MB-1GB RAM | Balanced — good for voice commands |
| **small** | ~480MB | ~1.5GB RAM | Better accuracy, more CPU |
| **medium** | ~1.5GB | ~3GB+ RAM | High accuracy, slower |

**Check RAM before choosing:** on Windows use PowerShell `Get-CimInstance Win32_OperatingSystem` to read `TotalVisibleMemorySize` (kB) and `FreePhysicalMemory` (kB). If free RAM is under ~1GB, use `tiny` or `base` — not `medium`.

### Config

In `~/.hermes/config.yaml`:

```yaml
stt:
  enabled: true
  provider: local
  local:
    model: base          # tiny, base, small, medium, large-v3
    language: "en"       # optional: "en", "es", "fr", "de", "ja", etc.
                        # defaults to auto-detect when absent
```

When `language` is set, faster-whisper runs in non-auto-detect mode and skips the language-identification pass — slightly faster and more accurate for the target language. Set it when you know the language in advance (e.g. `"es"` for Spanish, `"en"` for English).

## TTS Options

### Edge TTS (free, no install, online)

Built into Hermes — no extra packages. Picks a Microsoft neural voice:

```yaml
tts:
  provider: edge
  edge:
    voice: "en-GB-Ryan"    # calm British male — Jarvis-like tone
```

Good Jarvis-feel voices:
- `en-GB-Ryan` — British, deep, calm
- `en-US-GuyNeural` — American male, authoritative
- `en-US-JamesNeural` — another American male option

### ElevenLabs (premium, best quality)

Requires an API key in `~/.hermes/.env`:

```
ELEVENLABS_API_KEY=sk_...
```

```yaml
tts:
  provider: elevenlabs
  elevenlabs:
    voice: "Marcus"            # or any ElevenLabs voice ID
    model: "eleven_multilingual_v2"
```

This gives the closest to a real "Jarvis" voice — ultra-realistic, smooth.

### Local TTS (offline)

Options: **Piper** (neural, offline, CPU-friendly), **NeuTTS**, **KittenTTS**. Each requires its own install — pick one and follow its docs. Piper is the most mature local option.

## Full Example Config

```yaml
stt:
  enabled: true
  provider: local
  local:
    model: base

tts:
  provider: edge
  edge:
    voice: "en-GB-Ryan"

# Optional: shared model cache (set as env var, not here)
# HF_HOME = C:\Users\<user>\.huggingface
```

## Using Voice in Hermes

Once configured, use slash commands in CLI or desktop:

- `/voice on` — speech-to-speech: speak, Hermes hears via STT, responds with TTS
- `/voice tts` — Hermes always responds with voice (text input still works)
- `/voice off` — back to text only

## Pitfalls

- **Desktop shows old config after change.** Config changes in `config.yaml` do not hot-reload — a running desktop app keeps the old config in memory. After any `config.yaml` edit, kill all Hermes processes and relaunch the desktop for changes to take effect. Verify the backend is using the Hermes venv Python (the one with faster-whisper installed), not a system Python: `tasklist | findstr python` and check the path.

- **pip not in Hermes venv.**
- **Windows path globbing.** Paths with `*` in their name (like `python-3.14.7+202****0901-win32-x64`) break when used directly in shell globs. Resolve the directory first into a variable, then reference it: `DIR=$(ls -d "path"*); "$DIR/python.exe" ...`.
- **RAM exhaustion with large STT models.** The i3-N305 / 7.7GB system with 0.7GB free cannot run `medium` or `large-v3` Whisper models comfortably. Start with `base` or `tiny` and upgrade only after confirming headroom.
- **Edge TTS is online only.** Edge TTS calls Microsoft's service — no internet means no TTS. For fully offline TTS, use Piper or another local option instead.
- **Don't put TTS voice names in `.env`.** Voice selection is a preference, not a credential — it goes in `config.yaml`, not `.env`.
- **Desktop app needs a running gateway.** Voice features in the desktop app require a Hermes gateway backend to be running for STT processing and TTS playback routing. The Electron window alone is just the frontend.
