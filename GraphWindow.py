from pathlib import Path

from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class GraphWindow(QWidget):
    """Minimal Step 1 stub. Full implementation in Step 2 after approval."""

    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.setWindowTitle("Graph Window")

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Graph Window - Step 2 placeholder"))

        style_path = Path(__file__).with_name("style.qss")
        try:
            with open(style_path, "r", encoding="utf-8") as style_file:
                self.setStyleSheet(style_file.read())
        except FileNotFoundError:
            pass
