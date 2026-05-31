import random
from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QColor
from PyQt6.QtCore import QTimer

class ParticleWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.particles = []
        
        # Exact background color matching: Neon Cyans and Hot Electric Magentas
        self.colors = [
            QColor(0, 240, 255, 220),   # Neon Cyan (High Brightness)
            QColor(0, 240, 255, 120),   # Soft Cyan Glow
            QColor(255, 0, 127, 200),   # Electric Magenta/Purple
            QColor(255, 0, 127, 100),   # Soft Purple Glow
            QColor(139, 92, 246, 180)   # Background Core Violet
        ]

        # Mixed sizes to look like varying depth fields of data stream
        for _ in range(75):
            self.particles.append({
                "x": random.uniform(0, 1200),
                "y": random.uniform(0, 700),
                "size": random.uniform(2.5, 6.0), 
                "speed": random.uniform(0.3, 1.1),
                "color": random.choice(self.colors)
            })

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_particles)
        self.timer.start(25)

    def update_particles(self):
        for p in self.particles:
            # Gentle drift upward
            p["y"] -= p["speed"]
            
            if p["y"] < -10:
                p["y"] = self.height() + 10
                p["x"] = random.uniform(0, self.width())

        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        for p in self.particles:
            painter.setBrush(p["color"])
            painter.setPen(QColor(0, 0, 0, 0)) # Clean edge
            painter.drawEllipse(
                int(p["x"]),
                int(p["y"]),
                int(p["size"]),
                int(p["size"])
            )