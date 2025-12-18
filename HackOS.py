import sys
from PySide6.QtWidgets import QApplication, QPushButton

app = QApplication(sys.argv)

button = QPushButton("Hello, PySide")
button.resize(300, 100)
button.show()

sys.exit(app.exec())
