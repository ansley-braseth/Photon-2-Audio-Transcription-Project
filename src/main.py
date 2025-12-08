import subprocess
import os
from faster_whisper import WhisperModel

# Set working directory
os.chdir("C:/Users/ansle/Downloads/EE1301/EE1301_Final_Project")

# Step 1: Capture serial output from Particle and save to t1.hex
print("Recording from Particle Serial Monitor... Press Ctrl+C when done.")
try:
    subprocess.run('particle serial monitor | tee t1.hex', shell=True)
except KeyboardInterrupt:
    print("\nSerial monitor stopped by user, continuing...")

# Step 2: Convert hex file to WAV (original version)
print("Converting t1.hex to t1.wav...")
subprocess.run('xxd -r -p t1.hex t1.wav', shell=True)

# Step 3: Load Whisper model
print("Loading Whisper model...")
model = WhisperModel("small", device="cpu")

# Step 4: Transcribe WAV file
audio_path = "C:/Users/ansle/Downloads/EE1301/EE1301_Final_Project/t1.wav"
print(f"Transcribing {audio_path}...")
segments, info = model.transcribe(audio_path)

# Step 5: Combine segments into a single string
transcript = " ".join([segment.text for segment in segments])

# Step 6: APPEND transcript to transcript.txt
transcript_file = "C:/Users/ansle/Downloads/EE1301/EE1301_Final_Project/transcript.txt"
with open(transcript_file, "a", encoding="utf-8") as f:
    f.write(transcript + "\n")  # add newline between recordings

print(f"Transcription complete! Appended to {transcript_file}")