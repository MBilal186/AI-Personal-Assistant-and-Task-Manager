import os
from PyQt6.QtWidgets import QWidget, QLabel, QPushButton
from PyQt6.QtGui import QPixmap, QFont
from PyQt6.QtCore import Qt, QPropertyAnimation

from frontend.main_window import MainWindow
from frontend.particles import ParticleWidget

class SplashScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI Productivity Assistant")
        
        # Set a default starting size, but allow resizing/maximizing
        self.resize(1200, 700)
        self.setMinimumSize(800, 500)

        # Cache the raw image path so we can reload it dynamically during window resizes
        current_dir = os.path.dirname(__file__)
        self.image_path = os.path.join(current_dir, "..", "assets", "bg.jpg")
        self.raw_pixmap = QPixmap(self.image_path)

        # ---------------- 1. BACKGROUND IMAGE ---------------- #
        self.bg = QLabel(self)
        self.bg.setScaledContents(False) # Handled manually in resizeEvent for precision

        # ---------------- 2. MATCHED PARTICLES LAYER ---------------- #
        self.particles = ParticleWidget(self)

        # ---------------- 3. ATTRACTIVE SCI-FI TYPOGRAPHY ---------------- #
        self.title = QLabel(self)
        self.title.setText(
            "<span style='font-weight: 900; color: #00f0ff; font-family: \"Courier New\", Monaco, monospace;'>[</span>"
            "<span style='font-weight: 900; color: #00f0ff;'>AI</span>"
            "<span style='font-weight: 900; color: #00f0ff; font-family: \"Courier New\", Monaco, monospace;'>]</span>&nbsp;"
            "<span style='font-weight: 700; color: #ffffff; letter-spacing: 4px;'>PRODUCTIVITY ASSISTANT</span>"
        )
        self.title.setFont(QFont("Segoe UI", 24))
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setStyleSheet("background: transparent; border: none; color: white;")

        # ---------------- 4. BUTTON (Matching Neon Core) ---------------- #
        self.start_btn = QPushButton("START ASSISTANT", self)
        self.start_btn.setFixedSize(260, 48)
        self.start_btn.setStyleSheet("""
            QPushButton {
                background-color: #00f0ff;
                color: #0c0f1d;
                border: 1px solid #ff007f;
                border-radius: 24px;
                font-size: 12px;
                font-weight: 900;
                letter-spacing: 2px;
            }
            QPushButton:hover {
                background-color: #ffffff;
                color: #0c0f1d;
                border: 2px solid #00f0ff;
            }
            QPushButton:pressed {
                background-color: #ff007f;
                color: white;
            }
        """)
        self.start_btn.clicked.connect(self.open_main_window)

        # ---------------- FADE ANIMATION ---------------- #
        self.fade_animation()

    def resizeEvent(self, event):
        """Triggered automatically whenever the user resizes or maximizes the window."""
        w = self.width()
        h = self.height()

        # Update background geometry to track full container window
        self.bg.setGeometry(0, 0, w, h)
        
        # Scale background image using IgnoreAspectRatio to snap edges perfectly inside standard layouts
        if not self.raw_pixmap.isNull():
            self.bg.setPixmap(
                self.raw_pixmap.scaled(
                    w, h, 
                    Qt.AspectRatioMode.IgnoreAspectRatio, 
                    Qt.TransformationMode.SmoothTransformation
                )
            )

        # Update particle system boundaries
        self.particles.setGeometry(0, 0, w, h)

        # Dynamically calculate positions so elements remain centered inside the frame
        # title height is 60, centered at roughly 35% down the interface height
        title_y = int(h * 0.44)
        self.title.setGeometry(0, title_y, w, 60)

        # Button is positioned slightly below the title frame dynamically
        btn_x = int((w - self.start_btn.width()) / 2)
        btn_y = title_y + 90
        self.start_btn.move(btn_x, btn_y)

        super().resizeEvent(event)

    def fade_animation(self):
        self.anim = QPropertyAnimation(self, b"windowOpacity")
        self.anim.setDuration(1200)
        self.anim.setStartValue(0.0)
        self.anim.setEndValue(1.0)
        self.anim.start()

    def open_main_window(self):
        self.main_window = MainWindow()
        self.main_window.show()
        self.close()