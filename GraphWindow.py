from pathlib import Path

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class GraphWindow(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.setWindowTitle("Graph Window")
        self.setMinimumSize(900, 520)

        self.setupUI()
        self.load_stylesheet()

    def load_stylesheet(self):
        style_path = Path(__file__).with_name("style.qss")
        try:
            with open(style_path, "r", encoding="utf-8") as style_file:
                self.setStyleSheet(style_file.read())
        except FileNotFoundError:
            pass

    def setupUI(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(16, 16, 16, 16)
        main_layout.setSpacing(16)

        # --- Left side: plot area ---
        self.figure = Figure(figsize=(6, 4))
        self.canvas = FigureCanvas(self.figure)
        self.axes = self.figure.add_subplot(111)
        self.reset_axes()
        self.figure.tight_layout()
        self.axes.set_xlim(0.0, 1.0)
        self.axes.set_ylim(0.0, 1.0)
        self.canvas.draw_idle()

        # --- Right side: controls panel ---
        controls_layout = QVBoxLayout()
        controls_layout.setSpacing(10)

        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])
        self.body_combo.setMinimumWidth(160)

        self.draw_button = QPushButton("Draw")
        self.clear_button = QPushButton("Clear")
        self.export_button = QPushButton("Export to CSV")

        self.draw_button.clicked.connect(self.on_draw_clicked)
        self.clear_button.clicked.connect(self.on_clear_clicked)
        self.export_button.clicked.connect(self.on_export_clicked)

        controls_layout.addWidget(self.body_combo)
        controls_layout.addWidget(self.draw_button)
        controls_layout.addWidget(self.clear_button)
        controls_layout.addWidget(self.export_button)
        controls_layout.addStretch(1)

        controls_panel = QWidget()
        controls_panel.setLayout(controls_layout)
        controls_panel.setFixedWidth(190)

        main_layout.addWidget(self.canvas, stretch=1)
        main_layout.addWidget(controls_panel)

    def reset_axes(self):
        self.axes.clear()
        self.axes.set_xlabel("Time (s)")
        self.axes.set_ylabel("Temperature (°C)")
        self.axes.set_xlim(0.0, 1.0)
        self.axes.set_ylim(0.0, 1.0)
        self.canvas.draw_idle()

    def on_draw_clicked(self):
        # UI-only step: plotting logic will be added later.
        pass

    def on_clear_clicked(self):
        self.reset_axes()

    def on_export_clicked(self):
        # UI-only step: CSV export logic will be added later.
        pass
