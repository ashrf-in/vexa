import asyncio
import websockets
import json
import wave
import numpy as np
import uuid

async def stream_audio():
    async with websockets.connect("ws://localhost:9090") as ws:
        uid = str(uuid.uuid4())
        payload = {
            "uid": uid,
            "language": "en",
            "task": "transcribe",
            "model": "large-v3",
            "use_vad": True,
            "platform": "google_meet",
            "meeting_id": "abc-defg-hij",
            "meeting_url": "abc-defg-hij",
            "token": "dummy"
        }
        await ws.send(json.dumps(payload))
        print("Sent configuration payload.")
        
        with wave.open("test_loop.wav", "rb") as w:
            frames = w.getnframes()
            audio_data = w.readframes(frames)
            raw_data = np.frombuffer(buffer=audio_data, dtype=np.int16)
            audio_array = raw_data.astype(np.float32) / 32768.0
            
            chunk_size = 4096
            for i in range(0, len(audio_array), chunk_size):
                chunk = audio_array[i:i+chunk_size]
                await ws.send(chunk.tobytes())
                await asyncio.sleep(0.01) # Simulate real-time faster stream
                
        # Send end of audio
        await ws.send(b"END_OF_AUDIO")
        print("Finished sending audio. Waiting for transcription from Groq...")

        try:
            while True:
                msg = await asyncio.wait_for(ws.recv(), timeout=30.0)
                print("Received from server:", msg)
                try:
                    data = json.loads(msg)
                    if "segments" in data and len(data["segments"]) > 0:
                        print("✅ Transcription successful! Pipeline is working.")
                except:
                    pass
        except asyncio.TimeoutError:
            print("Finished receiving messages.")

if __name__ == "__main__":
    asyncio.run(stream_audio())
