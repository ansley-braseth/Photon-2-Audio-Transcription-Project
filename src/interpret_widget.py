from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QTextEdit
from openai import OpenAI

class InterpretWidget(QWidget):
    def __init__(self):
        super().__init__()

        # Load transcript
        try:
            with open("transcript.txt", "r", encoding="utf-8") as f:
                self.transcript = f.read()
        except FileNotFoundError:
            self.transcript = ""

        # Initialize client
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key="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",
        )

        # Layout
        layout = QVBoxLayout()
        self.prompt_input = QLineEdit()
        self.prompt_input.setPlaceholderText("Enter Prompt")
        self.button = QPushButton("Interpret")
        self.result = QTextEdit()
        self.result.setReadOnly(True)
        layout.addWidget(self.prompt_input)
        layout.addWidget(self.button)
        layout.addWidget(self.result)
        self.setLayout(layout)

        self.button.clicked.connect(self.run_interpret)

    def get_name(self):
        return "Interpret"

    def run_interpret(self):
        user_prompt = self.prompt_input.text()
        if not user_prompt:
            self.result.setText("Please enter a prompt.")
            return

        full_prompt = f"Here is the transcript:\n\n{self.transcript}\n\nYour task: {user_prompt}"

        completion = self.client.chat.completions.create(
            extra_headers={
                "HTTP-Referer": "https://example.com",
                "X-Title": "EE1301 Project",
            },
            model="meta-llama/llama-3.2-3b-instruct:free",
            messages=[{"role": "user", "content": full_prompt}]
        )

        self.result.setText(completion.choices[0].message.content)