from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QTextEdit
from collections import Counter
import re

class PhraseFrequencyWidget(QWidget):
    def __init__(self):
        super().__init__()

        # Load transcript text
        try:
            with open("transcript.txt", "r", encoding="utf-8") as f:
                self.text = f.read()
        except FileNotFoundError:
            self.text = ""

        # Layout
        layout = QVBoxLayout()

        # Inputs
        self.top_n_input = QLineEdit()
        self.top_n_input.setPlaceholderText("Enter number of top results")

        self.words_per_phrase_input = QLineEdit()
        self.words_per_phrase_input.setPlaceholderText("Amount of words per phrase")

        self.stopwords_input = QLineEdit()
        self.stopwords_input.setPlaceholderText("Remove stopwords? (y/n)")

        # Button
        self.button = QPushButton("Show Phrase Frequencies")

        # Output area
        self.result = QTextEdit()
        self.result.setReadOnly(True)

        # Add widgets to layout
        layout.addWidget(self.top_n_input)
        layout.addWidget(self.words_per_phrase_input)
        layout.addWidget(self.stopwords_input)
        layout.addWidget(self.button)
        layout.addWidget(self.result)
        self.setLayout(layout)

        # Connect button
        self.button.clicked.connect(self.show_phrase_frequencies)

    def get_name(self):
        return "Phrase Frequency"

    # -------------------------------
    # Phrase Frequency Logic
    # -------------------------------
    def show_phrase_frequencies(self):
        # Top N
        try:
            top_n = int(self.top_n_input.text())
        except:
            top_n = 10

        # Phrase length
        try:
            phrase_len = int(self.words_per_phrase_input.text())
            if phrase_len < 1:
                phrase_len = 1
        except:
            phrase_len = 2

        remove_stopwords = self.stopwords_input.text().strip().lower() == "y"

        stopwords = {
            "the", "and", "a", "an", "to", "in", "on", "for", "of",
            "it", "is", "that", "this", "with", "as", "at", "be", "if",
            "you", "i", "me", "we", "they", "he", "she", "them",
            "but", "or", "not", "so", "just", "yeah", "um", "uh"
        }

        # Clean + lowercase text
        text = self.text.lower()

        # Extract words
        words = re.findall(r"[a-zA-Z]+", text)
        words = [w for w in words if len(w) > 1]

        if remove_stopwords:
            words = [w for w in words if w not in stopwords]

        # Build phrases of N words
        phrases = []
        for i in range(len(words) - phrase_len + 1):
            phrase = " ".join(words[i:i + phrase_len])
            phrases.append(phrase)

        counter = Counter(phrases)
        top_phrases = counter.most_common(top_n)

        # Output
        self.result.clear()
        if not top_phrases:
            self.result.append("No phrases found.")
            return

        for phrase, count in top_phrases:
            self.result.append(f"{phrase}: {count}")