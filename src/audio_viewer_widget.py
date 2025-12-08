from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QTextEdit, QLabel, QHBoxLayout, QMessageBox, QSlider
)
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtCore import QUrl, QTimer, Qt
import os
import wave
import numpy as np


def convert_8bit_to_16bit_fullrange(input_path, output_path):
    with wave.open(input_path, 'rb') as wf:
        params = wf.getparams()
        if params.sampwidth != 1:
            print("Not 8-bit WAV, skipping conversion")
            return input_path

        frames = np.frombuffer(wf.readframes(params.nframes), dtype=np.uint8)
        frames_16 = ((frames.astype(np.int16) - 128) << 8)

        with wave.open(output_path, 'wb') as out_wf:
            out_wf.setnchannels(params.nchannels)
            out_wf.setsampwidth(2)
            out_wf.setframerate(params.framerate)
            out_wf.writeframes(frames_16.tobytes())

    return output_path


class AudioViewerWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Audio & Hex Viewer")

        # Fixed paths
        self.hex_path = r"C:\Users\ansle\Downloads\EE1301\EE1301_Final_Project\t1.hex"
        self.wav_path = r"C:\Users\ansle\Downloads\EE1301\EE1301_Final_Project\t1.wav"
        self.wav_16bit_path = r"C:\Users\ansle\Downloads\EE1301\EE1301_Final_Project\t1_16bit.wav"

        # --- Hex display ---
        self.hex_label = QLabel("t1.hex content:")
        self.hex_text = QTextEdit()
        self.hex_text.setReadOnly(True)

        self.reload_button = QPushButton("Reload Files")
        self.reload_button.clicked.connect(self.load_files)

        # --- Audio player ---
        self.audio_label = QLabel("t1.wav player:")
        self.player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.player.setAudioOutput(self.audio_output)

        self.play_button = QPushButton("Play")
        self.pause_button = QPushButton("Pause")
        self.duration_label = QLabel("0:00 / 0:00")

        # --- Playback slider ---
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, 1000)
        self.slider.sliderMoved.connect(self.seek_position)

        self.play_button.clicked.connect(self.play_audio)
        self.pause_button.clicked.connect(self.pause_audio)
        self.player.durationChanged.connect(self.update_duration)
        self.player.positionChanged.connect(self.update_position)
        self.player.errorOccurred.connect(self.handle_error)

        # --- Refresh button ---
        self.refresh_button = QPushButton("Refresh (8-bit → 16-bit)")
        self.refresh_button.clicked.connect(self.refresh_files)

        # --- Layout ---
        layout = QVBoxLayout()
        layout.addWidget(self.hex_label)
        layout.addWidget(self.hex_text)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.reload_button)
        button_layout.addWidget(self.refresh_button)
        layout.addLayout(button_layout)

        layout.addWidget(self.audio_label)

        audio_controls = QHBoxLayout()
        audio_controls.addWidget(self.play_button)
        audio_controls.addWidget(self.pause_button)
        audio_controls.addWidget(self.duration_label)
        layout.addLayout(audio_controls)
        layout.addWidget(self.slider)

        self.setLayout(layout)

        # Internal state
        self.duration_ms = 0

        # Defer loading to avoid crashes during init
        QTimer.singleShot(100, self.load_files)

    def load_files(self):
        # Load hex safely
        if os.path.exists(self.hex_path):
            try:
                with open(self.hex_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    if len(content) > 500000:
                        content = content[:500000] + "\n... [truncated]"
                    self.hex_text.setPlainText(content)
            except Exception as e:
                self.hex_text.setPlainText(f"Error reading t1.hex: {e}")
        else:
            self.hex_text.setPlainText("t1.hex file not found.")

        # Load audio safely
        if os.path.exists(self.wav_16bit_path):
            try:
                with wave.open(self.wav_16bit_path, 'rb') as w:
                    if w.getnchannels() not in [1, 2] or w.getsampwidth() not in [1, 2]:
                        self.audio_label.setText("t1.wav format not supported.")
                        self.player.setSource(QUrl())
                        return
                self.player.setSource(QUrl.fromLocalFile(self.wav_16bit_path))
            except Exception as e:
                self.audio_label.setText(f"Error opening WAV: {e}")
                self.player.setSource(QUrl())
        else:
            self.audio_label.setText("t1_16bit.wav not found.")
            self.player.setSource(QUrl())

    def refresh_files(self):
        # Convert 8-bit → 16-bit first
        if os.path.exists(self.wav_path):
            convert_8bit_to_16bit_fullrange(self.wav_path, self.wav_16bit_path)

        # Reload hex + audio
        self.load_files()

    def play_audio(self):
        if not self.player.source().isValid():
            QMessageBox.warning(self, "Audio not found", "t1.wav file is missing or invalid.")
            return
        self.player.play()

    def pause_audio(self):
        self.player.pause()

    def update_duration(self, ms):
        self.duration_ms = ms
        self.slider.setRange(0, ms)
        self.update_position(self.player.position())

    def update_position(self, pos):
        self.slider.blockSignals(True)
        self.slider.setValue(pos)
        self.slider.blockSignals(False)
        seconds_total = self.duration_ms // 1000
        seconds = pos // 1000
        self.duration_label.setText(f"{seconds//60}:{seconds%60:02d} / {seconds_total//60}:{seconds_total%60:02d}")

    def seek_position(self, pos):
        self.player.setPosition(pos)

    def handle_error(self, error, msg):
        QMessageBox.critical(self, "Audio Error", f"Audio playback error: {msg}")

    def get_name(self):
        return "Audio & Hex Viewer"