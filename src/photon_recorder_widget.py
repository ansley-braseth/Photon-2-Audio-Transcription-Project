import os
import subprocess
import threading

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QLabel, QTextEdit, QMessageBox
)
from PySide6.QtCore import Signal, QObject, Qt

from faster_whisper import WhisperModel


# ---------------- Signals ----------------
class WorkerSignals(QObject):
    output = Signal(str)
    finished = Signal()


# ---------------- Worker Thread ----------------
class PhotonRecorderWorker(threading.Thread):
    def __init__(self, signals):
        super().__init__()
        self.signals = signals
        self.stop_flag = False

        # Fixed working directory
        self.workdir = r"C:\Users\ansle\Downloads\EE1301\EE1301_Final_Project"

    def run(self):
        try:
            os.chdir(self.workdir)

            # STEP 1 — Launch external terminal correctly (blocking)
            self.signals.output.emit("[Opening external terminal]\n")

            terminal_cmd = (
                r'cd /d C:\Users\ansle\Downloads\EE1301\EE1301_Final_Project && '
                r'particle serial monitor | tee t1.hex'
            )

            proc = subprocess.Popen(
             ["cmd.exe", "/k", terminal_cmd],
              creationflags=subprocess.CREATE_NEW_CONSOLE
            )

            self.signals.output.emit("[External terminal opened — waiting for close...]\n")

            proc.wait()  # <-- THIS NOW WAITS FOR USER CTRL+C + EXIT

            # STEP 2 — Convert HEX → WAV
            self.signals.output.emit("Converting t1.hex → t1.wav...\n")
            subprocess.run("xxd -r -p t1.hex t1.wav", shell=True)

            # STEP 3 — Load Whisper
            self.signals.output.emit("Loading Whisper model...\n")
            model = WhisperModel("small", device="cpu")

            # STEP 4 — Transcribe
            audio_path = os.path.join(self.workdir, "t1.wav")
            self.signals.output.emit(f"Transcribing {audio_path}...\n")

            segments, info = model.transcribe(audio_path)
            transcript = " ".join([seg.text for seg in segments])

            # STEP 5 — Append to file
            transcript_file = os.path.join(self.workdir, "transcript.txt")
            with open(transcript_file, "a", encoding="utf-8") as f:
                f.write(transcript + "\n")

            self.signals.output.emit(
                "[Transcription complete! Added to transcript.txt]\n"
            )

        except Exception as e:
            self.signals.output.emit(f"[ERROR] {e}\n")

        # Tell the widget we’re done
        self.signals.finished.emit()


# ---------------- GUI Widget ----------------
class PhotonRecorderWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Photon 2 Recorder & Transcriber")

        # UI Elements
        self.status = QLabel("Status: Idle")
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setStyleSheet("font-family: Consolas;")

        self.start_btn = QPushButton("Start Recording")
        self.start_btn.clicked.connect(self.start_recording)

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.status)
        layout.addWidget(self.output)
        layout.addWidget(self.start_btn)
        self.setLayout(layout)

        # Worker
        self.signals = WorkerSignals()
        self.signals.output.connect(self.append_output)
        self.signals.finished.connect(self.done)

        self.worker = None

    def append_output(self, text):
        self.output.append(text)

    def start_recording(self):
        self.output.clear()
        self.status.setText("Status: Running (check external terminal)...")
        self.start_btn.setEnabled(False)

        self.worker = PhotonRecorderWorker(self.signals)
        self.worker.start()

    def done(self):
        self.status.setText("Status: Finished")
        self.start_btn.setEnabled(True)

    def get_name(self):
        return "Photon 2 Recorder"