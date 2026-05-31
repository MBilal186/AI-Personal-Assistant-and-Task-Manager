import sys

from PyQt6.QtWidgets import QApplication

from frontend.splash_screen import SplashScreen


app = QApplication(sys.argv)

window = SplashScreen()

window.show()

sys.exit(app.exec())