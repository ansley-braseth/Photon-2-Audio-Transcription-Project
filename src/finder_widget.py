from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton
import re
from collections import Counter

class FinderWidget(QWidget):
    def __init__(self):
        super().__init__()

        # Load transcript
        try:
            with open("transcript.txt", "r", encoding="utf-8") as f:
                text = f.read()
        except FileNotFoundError:
            text = ""
        self.freq = self.preprocess_text(text)

        # Layout
        layout = QVBoxLayout()
        self.input = QLineEdit()
        self.input.setPlaceholderText("Enter a word to search")
        self.button = QPushButton("Search")
        self.result = QLabel("")
        layout.addWidget(self.input)
        layout.addWidget(self.button)
        layout.addWidget(self.result)
        self.setLayout(layout)

        self.button.clicked.connect(self.search_word)
        self.input.returnPressed.connect(self.search_word) 

    def get_name(self):
        return "Finder"

    # --- Original functions ---
    def clean_word(self, word):
        if len(word) == 1:
            return None
        if re.fullmatch(r"[0-9]+", word):
            return None
        return word

    def preprocess_text(self, text):
        text = text.lower()
        words = re.findall(r"[a-zA-Z']+", text)
        cleaned = []
        for w in words:
            w = self.clean_word(w)
            if w:
                cleaned.append(w)
        return Counter(cleaned)

    def search_word(self):
        query = self.input.text().lower()
        cleaned = self.clean_word(query)
        if not cleaned:
            self.result.setText("Word ignored (too short or numeric).")
            return
        count = self.freq.get(cleaned, 0)
        if count > 0:
            self.result.setText(f"'{query}' appears {count} time(s).")
        else:
            self.result.setText(f"'{query}' does NOT appear.")