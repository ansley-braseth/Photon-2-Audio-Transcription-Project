import os
from faster_whisper import WhisperModel

# Path to your WAV file
audio_path = "C:/Users/ansle/Downloads/EE1301/EE1301_Final_Project/t1.wav"

print("Loading Whisper model...")
model = WhisperModel("small", device="cpu")

print(f"Transcribing: {audio_path}")

segments, info = model.transcribe(audio_path)

# Build transcript
transcript = " ".join([segment.text for segment in segments])

# Output to screen
print("\n===== TRANSCRIPT =====")
print(transcript if transcript.strip() else "[No speech detected]")
print("======================\n")

# Write to file
output_path = "C:/Users/ansle/Downloads/EE1301/EE1301_Final_Project/transcript.txt"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(transcript)

print(f"Transcription saved to {output_path}")