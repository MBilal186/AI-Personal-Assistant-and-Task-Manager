from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTextEdit,
    QLineEdit,
    QPushButton
)

from backend.chatbot import chatbot_response
from backend.task_manager import get_tasks


class ChatbotWidget(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        self.chat_area = QTextEdit()
        self.chat_area.setReadOnly(True)

        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText(
            "Ask something..."
        )

        self.send_button = QPushButton("Send")

        self.send_button.clicked.connect(
            self.send_message
        )

        layout.addWidget(self.chat_area)
        layout.addWidget(self.user_input)
        layout.addWidget(self.send_button)

        self.setLayout(layout)

    def send_message(self):

        text = self.user_input.text()

        response = chatbot_response(
            text,
            get_tasks()
        )

        self.chat_area.append(f"You: {text}")
        self.chat_area.append(f"Bot: {response}\n")

        self.user_input.clear()