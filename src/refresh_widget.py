from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel

class RefreshWidget(QWidget):
    def __init__(self, audio_widget, transcript_widget):
        """
        Widget to refresh AudioViewerWidget and TranscriptViewerWidget.
        :param audio_widget: instance of AudioViewerWidget
        :param transcript_widget: instance of TranscriptViewerWidget
        """
        super().__init__()
        self.setWindowTitle("Refresh Audio & Transcript")

        self.audio_widget = audio_widget
        self.transcript_widget = transcript_widget

        # UI Elements
        self.status_label = QLabel("Press Refresh to reload Audio & Transcript widgets.")
        self.refresh_btn = QPushButton("Refresh Audio & Transcript")
        self.refresh_btn.clicked.connect(self.refresh_all)

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.status_label)
        layout.addWidget(self.refresh_btn)
        self.setLayout(layout)

    def refresh_all(self):
        """Call the load/refresh methods on both widgets."""
        try:
            if hasattr(self.audio_widget, "load_files"):
                self.audio_widget.load_files()
            if hasattr(self.transcript_widget, "load_files"):
                self.transcript_widget.load_files()
            self.status_label.setText("Refreshed Audio & Transcript successfully.")
        except Exception as e:
            self.status_label.setText(f"Error refreshing: {e}")

    def get_name(self):
        return "Refresh"