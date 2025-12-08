import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QListWidget, QWidget, QHBoxLayout, QStackedWidget
from PySide6.QtCore import Qt

# Import tool widgets (same folder)
from finder_widget import FinderWidget
from frequency_widget import FrequencyWidget
from phrase_frequency_widget import PhraseFrequencyWidget
from interpret_widget import InterpretWidget
from transcript_viewer_widget import TranscriptViewerWidget
from audio_viewer_widget import AudioViewerWidget
from photon_recorder_widget import PhotonRecorderWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Transcript Tools")
        self.resize(900, 600)

        # Sidebar list
        self.sidebar = QListWidget()
        self.sidebar.setFixedWidth(200)

        # Stack of tool pages
        self.stack = QStackedWidget()

        # Create tool widgets
        self.tools = [
            FinderWidget(),
            FrequencyWidget(),
            PhraseFrequencyWidget(),
            InterpretWidget(),
            TranscriptViewerWidget(),
            AudioViewerWidget(),
            PhotonRecorderWidget(),
        ]


        # Add tools to sidebar + stack
        for tool in self.tools:
            self.sidebar.addItem(tool.get_name())
            self.stack.addWidget(tool)

        # Change pages when sidebar clicked
        self.sidebar.currentRowChanged.connect(self.stack.setCurrentIndex)

        # Layout
        container = QWidget()
        layout = QHBoxLayout()
        layout.addWidget(self.sidebar)
        layout.addWidget(self.stack)
        container.setLayout(layout)

        self.setCentralWidget(container)

        # Select first item
        self.sidebar.setCurrentRow(0)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())