"""
Nama: Fairuza Luthfiana
NIM: F1D02310111
"""

import sys
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow

app = QApplication(sys.argv)

with open(r"C:\Users\rival\belajar-pyside6\supermarket_dashboard\style\style.qss", "r") as file:
    app.setStyleSheet(file.read())

window = MainWindow()
window.show()

sys.exit(app.exec())