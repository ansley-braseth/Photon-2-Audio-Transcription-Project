from PySide6.QtWidgets import QWidget, QVBoxLayout, QTextEdit, QPushButton, QApplication
from PySide6.QtCore import Qt

class TranscriptViewerWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.setLayout(QVBoxLayout())

        # Load transcript once
        self.load_transcript()

        # Text area (read-only)
        self.text_area = QTextEdit()
        self.text_area.setReadOnly(True)
        self.text_area.setText(self.transcript_text)
        self.layout().addWidget(self.text_area)

        # Copy button
        self.copy_button = QPushButton("Copy to Clipboard")
        self.copy_button.clicked.connect(self.copy_to_clipboard)
        self.layout().addWidget(self.copy_button)

        # Refresh button
        self.refresh_button = QPushButton("Refresh Transcript")
        self.refresh_button.clicked.connect(self.refresh_transcript)
        self.layout().addWidget(self.refresh_button)

    def load_transcript(self):
        try:
            with open("transcript.txt", "r", encoding="utf-8") as f:
                self.transcript_text = f.read()
        except FileNotFoundError:
            self.transcript_text = "transcript.txt not found."

    def refresh_transcript(self):
        self.load_transcript()
        self.text_area.setText(self.transcript_text)

    def copy_to_clipboard(self):
        clipboard = QApplication.clipboard()
        clipboard.setText(self.transcript_text)

    def get_name(self):
        return "Transcript Viewer"