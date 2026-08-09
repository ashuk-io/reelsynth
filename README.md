# reelsynth
AI-powered reel generator 🎬 Converts text to audio using ElevenLabs, then voiceovers images into short video reels with FFmpeg. Perfect for storytelling, content creation, and portfolio demos.

**Key features**
- Upload images and a description via the web UI
- Automatically generate speech from the description (ElevenLabs)
- Concatenate images and audio into a vertical MP4 using `ffmpeg`

**Tools used**
- Flask – web framework
- ElevenLabs Python client – TTS
- FFmpeg – video processing (required on host system)

## Quick setup

1. Create a Python virtual environment and activate it:

```powershell
python -m venv env
.\env\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Provide your ElevenLabs API key by either:
- creating `config.py` from `config.example.py` (NOT committed), or
- exporting the environment variable `ELEVENLABS_API_KEY`.

```powershell
$env:ELEVENLABS_API_KEY = "your_real_key_here"
```

4. Ensure `ffmpeg` is installed and available on PATH.

5. Run the app:

```powershell
python main.py
```

6. Use the UI at `http://127.0.0.1:5000/` to create reels. A background process `generation_process.py` (can be run separately) will convert uploads into videos and write them to `static/reels/`.

## Security & git
- `config.py` and `user_uploads/` are ignored via `.gitignore`.
- DO NOT commit your `ELEVENLABS_API_KEY` or any generated reels/uploads.

## Suggestions
- Consider using environment variables and a process manager (systemd, PM2) to run `generation_process.py`.
- Add unit tests around file handling and ffmpeg invocation for robustness.
- Add input validation and size limits for uploads.

