"""
Test the Groq Whisper transcription pipeline directly.

Reads REMOTE_TRANSCRIBER_* env vars (same as the whisperlive container uses)
so this test validates the same credentials and model the live service will use.

Usage:
    python test_groq_pipeline.py [audio_file]

Defaults to test_loop.wav in the same directory.
"""

import os
import sys
import httpx

GROQ_URL = os.environ.get(
    "REMOTE_TRANSCRIBER_URL",
    "https://api.groq.com/openai/v1/audio/transcriptions",
)
API_KEY = os.environ.get("REMOTE_TRANSCRIBER_API_KEY", "").strip()
MODEL = os.environ.get("REMOTE_TRANSCRIBER_MODEL", "whisper-large-v3")
AUDIO_FILE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(__file__), "test_loop.wav"
)

if not API_KEY:
    sys.exit(
        "ERROR: REMOTE_TRANSCRIBER_API_KEY is not set.\n"
        "Export it or add it to .env: export REMOTE_TRANSCRIBER_API_KEY=gsk_..."
    )

print(f"Transcribing '{AUDIO_FILE}' via Groq ({MODEL}) ...")

with open(AUDIO_FILE, "rb") as f:
    response = httpx.post(
        GROQ_URL,
        headers={"Authorization": f"Bearer {API_KEY}"},
        data={
            "model": MODEL,
            "language": "en",
            "response_format": "verbose_json",
        },
        files={"file": (os.path.basename(AUDIO_FILE), f, "audio/wav")},
        timeout=60,
    )

if response.status_code != 200:
    sys.exit(f"ERROR: HTTP {response.status_code}\n{response.text}")

result = response.json()
text = result.get("text", "").strip()
segments = result.get("segments", [])

print(f"\n=== Transcript ===\n{text}\n")
print(f"Segments: {len(segments)}")
for seg in segments[:5]:
    print(f"  [{seg.get('start', 0):.1f}s -> {seg.get('end', 0):.1f}s] {seg.get('text', '').strip()}")

print("\nGroq pipeline OK")
