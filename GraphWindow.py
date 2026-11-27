from pathlib import Path
import csv
import os

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class GraphWindow(QWidget):
    def __init__(self, parent=None):
        super().__init__()
        self.main_window = parent
        self.setWindowTitle("Temperature Graphs")
        self.setMinimumSize(800, 600)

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
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(16, 16, 16, 16)
        main_layout.setSpacing(12)

        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(10)

        body_label = QLabel("Select Body:")
        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])

        self.plot_button = QPushButton("Plot")
        self.clear_button = QPushButton("Clear")
        self.export_button = QPushButton("Export to Excel")

        self.plot_button.clicked.connect(self.plot_graph)
        self.clear_button.clicked.connect(self.clear_graph)
        self.export_button.clicked.connect(self.export_to_excel)

        controls_layout.addWidget(body_label)
        controls_layout.addWidget(self.body_combo)
        controls_layout.addWidget(self.plot_button)
        controls_layout.addWidget(self.clear_button)
        controls_layout.addWidget(self.export_button)
        controls_layout.addStretch(1)

        self.figure = Figure(figsize=(6, 4))
        self.canvas = FigureCanvas(self.figure)
        self.ax = self.figure.add_subplot(111)

        main_layout.addLayout(controls_layout)
        main_layout.addWidget(self.canvas, stretch=1)

    def plot_graph(self):
        if len(self.main_window.time_history) == 0:
            return

        selected_body = self.body_combo.currentText()
        if selected_body == "Body 1":
            temps = self.main_window.body1_temp_history
        else:
            temps = self.main_window.body2_temp_history

        self.ax.plot(self.main_window.time_history, temps, label=selected_body)
        self.ax.set_title("Temperature vs Time")
        self.ax.set_xlabel("Time [s]")
        self.ax.set_ylabel("Temperature [°C]")
        self.ax.legend()
        self.ax.grid(True)
        self.canvas.draw()

    def clear_graph(self):
        self.ax.clear()
        self.ax.set_title("Temperature vs Time")
        self.ax.set_xlabel("Time [s]")
        self.ax.set_ylabel("Temperature [°C]")
        self.ax.grid(True)
        self.canvas.draw()

    def export_to_excel(self):
        if len(self.main_window.time_history) == 0:
            return

        filename = "heat_transfer_results.csv"
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Time [s]", "Body 1 Temp [C]", "Body 2 Temp [C]"])

            for i in range(len(self.main_window.time_history)):
                writer.writerow([
                    self.main_window.time_history[i],
                    self.main_window.body1_temp_history[i],
                    self.main_window.body2_temp_history[i]
                ])

        os.startfile(filename)