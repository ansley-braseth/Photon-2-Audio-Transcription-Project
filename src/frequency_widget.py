from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QTextEdit
from collections import Counter
import re

class FrequencyWidget(QWidget):
    def __init__(self):
        super().__init__()

        # Load transcript
        try:
            with open("transcript.txt", "r", encoding="utf-8") as f:
                self.text = f.read()
        except FileNotFoundError:
            self.text = ""

        # Layout
        layout = QVBoxLayout()
        self.top_n_input = QLineEdit()
        self.top_n_input.setPlaceholderText("Enter number of top words")
        self.stopwords_input = QLineEdit()
        self.stopwords_input.setPlaceholderText("Remove stopwords? (y/n)")
        self.button = QPushButton("Show Frequencies")
        self.result = QTextEdit()
        self.result.setReadOnly(True)
        layout.addWidget(self.top_n_input)
        layout.addWidget(self.stopwords_input)
        layout.addWidget(self.button)
        layout.addWidget(self.result)
        self.setLayout(layout)

        self.button.clicked.connect(self.show_frequencies)

    def get_name(self):
        return "Frequency"

    # --- Original logic ---
    def show_frequencies(self):
        try:
            top_n = int(self.top_n_input.text())
        except:
            top_n = 10

        remove_stopwords = self.stopwords_input.text().strip().lower() == "y"

        stopwords = {
            "the", "and", "a", "an", "to", "in", "on", "for", "of",
            "it", "is", "that", "this", "with", "as", "at", "be", "if",
            "you", "i", "me", "we", "they", "he", "she", "them",
            "but", "or", "not", "so", "just", "yeah", "um", "uh"
        }

        # Clean text
        text = self.text.lower()
        words = re.findall(r"[a-zA-Z]+", text)
        words = [w for w in words if len(w) > 1]

        if remove_stopwords:
            words = [w for w in words if w not in stopwords]

        counter = Counter(words)
        top_words = counter.most_common(top_n)

        # Output
        self.result.clear()
        for word, count in top_words:
            self.result.append(f"{word}: {count}")