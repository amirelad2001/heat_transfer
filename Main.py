import sys
from pathlib import Path

from PySide6.QtCore import Qt,QTimer
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QDoubleSpinBox,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from aboutwindow import AboutWindow
from GraphWindow import GraphWindow
from Body import Body


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.graph_window = GraphWindow(self)
        self.about_window = AboutWindow()
        self.is_running = False
        self.left_body = None
        self.right_body = None
        self.current_time = 0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []
        self.dt = 0.01
        self.timer = QTimer(self)
        self.timer.setInterval(int(self.dt * 1000))  
        self.timer.timeout.connect(self.timer_method)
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
        self.setWindowTitle("Heat Transfer")
        self.setMinimumSize(980, 680)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 20, 24, 20)
        main_layout.setSpacing(16)

        conductivity_layout = QVBoxLayout()
        conductivity_layout.setSpacing(4)

        self.conductivity_label = QLabel("Conductivity")
        self.conductivity_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.conductivity_label.setProperty("class", "sectionLabel")

        self.conductivity_spin = QDoubleSpinBox()
        self.conductivity_spin.setSuffix(" J/s°C")
        self.conductivity_spin.setDecimals(2)
        self.conductivity_spin.setMinimum(0.01)
        self.conductivity_spin.setMaximum(9999.99)
        self.conductivity_spin.setSingleStep(0.10)
        self.conductivity_spin.setValue(1.00)
        self.conductivity_spin.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.conductivity_spin.setFixedWidth(160)

        conductivity_layout.addWidget(self.conductivity_label)
        conductivity_layout.addWidget(self.conductivity_spin, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addLayout(conductivity_layout)

        bodies_row = QHBoxLayout()
        bodies_row.setSpacing(0)
        bodies_row.setContentsMargins(0, 0, 0, 0)

        self.left_slider = QSlider(Qt.Orientation.Vertical)
        self.left_slider.setRange(0, 200)
        self.left_slider.setValue(200)
        self.left_slider.setFixedHeight(280)
        self.left_slider.setTickPosition(QSlider.TickPosition.TicksBothSides)
        self.left_slider.setTickInterval(25)

        self.right_slider = QSlider(Qt.Orientation.Vertical)
        self.right_slider.setRange(0, 200)
        self.right_slider.setValue(0)
        self.right_slider.setFixedHeight(280)
        self.right_slider.setTickPosition(QSlider.TickPosition.TicksBothSides)
        self.right_slider.setTickInterval(25)

        self.body1 = QFrame()
        self.body1.setObjectName("body1")
        self.body1.setFixedSize(150, 280)

        self.body2 = QFrame()
        self.body2.setObjectName("body2")
        self.body2.setFixedSize(150, 280)

        self.conducting_bar = QFrame()
        self.conducting_bar.setObjectName("conductingBar")
        self.conducting_bar.setFixedHeight(34)
        self.conducting_bar.setMinimumWidth(220)

        bodies_row.addStretch(1)
        bodies_row.addWidget(self.left_slider, alignment=Qt.AlignmentFlag.AlignVCenter)
        bodies_row.addSpacing(18)
        bodies_row.addWidget(self.body1, alignment=Qt.AlignmentFlag.AlignVCenter)
        bodies_row.addWidget(self.conducting_bar, alignment=Qt.AlignmentFlag.AlignVCenter)
        bodies_row.addWidget(self.body2, alignment=Qt.AlignmentFlag.AlignVCenter)
        bodies_row.addSpacing(18)
        bodies_row.addWidget(self.right_slider, alignment=Qt.AlignmentFlag.AlignVCenter)
        bodies_row.addStretch(1)

        main_layout.addLayout(bodies_row)


        controls_row = QHBoxLayout()
        controls_row.setSpacing(24)

        left_controls = self.create_side_controls("left")
        right_controls = self.create_side_controls("right")

        center_controls = QVBoxLayout()
        center_controls.setSpacing(12)

        self.start_button = QPushButton("Start")
        self.start_button.setObjectName("startButton")
        self.start_button.setCheckable(True)
        self.start_button.setMinimumWidth(130)
        self.start_button.toggled.connect(self.start_stop_button_method)
        self.graphs_button = QPushButton("Graphs")
        self.graphs_button.setMinimumWidth(130)
        self.graphs_button.clicked.connect(self.open_graph_window)

        self.about_button = QPushButton("About")
        self.about_button.setMinimumWidth(130)
        self.about_button.clicked.connect(self.open_about_window)

        center_controls.addStretch(1)
        center_controls.addWidget(self.start_button, alignment=Qt.AlignmentFlag.AlignHCenter)
        center_controls.addWidget(self.graphs_button, alignment=Qt.AlignmentFlag.AlignHCenter)
        center_controls.addWidget(self.about_button, alignment=Qt.AlignmentFlag.AlignHCenter)
        center_controls.addStretch(1)

        controls_row.addStretch(1)
        controls_row.addLayout(left_controls, 0)
        controls_row.addStretch(1)
        controls_row.addLayout(center_controls, 0)
        controls_row.addStretch(1)
        controls_row.addLayout(right_controls, 0)
        controls_row.addStretch(1)

        main_layout.addLayout(controls_row)
        main_layout.addStretch(1)

        self.left_slider.valueChanged.connect(self.left_temperature_changed)
        self.right_slider.valueChanged.connect(self.right_temperature_changed)

        self.left_temperature_changed()
        self.right_temperature_changed()

        
    def create_side_controls(self, side):
        layout = QGridLayout()
        layout.setHorizontalSpacing(10)
        layout.setVerticalSpacing(10)

        temp_label = QLabel("Temp.")
        temp_label.setProperty("class", "sectionLabel")

        temp_display = QLabel()
        temp_display.setProperty("class", "tempValue")
        temp_display.setAlignment(Qt.AlignmentFlag.AlignCenter)
        temp_display.setFixedWidth(160)

        mass_label = QLabel("Mass")
        mass_label.setProperty("class", "sectionLabel")

        mass_spin = QDoubleSpinBox()
        mass_spin.setSuffix(" kg")
        mass_spin.setDecimals(2)
        mass_spin.setMinimum(0.01)
        mass_spin.setMaximum(9999.99)
        mass_spin.setSingleStep(0.10)
        mass_spin.setValue(10.00)
        mass_spin.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        mass_spin.setFixedWidth(160)

        heat_cap_label = QLabel("heat cap.")
        heat_cap_label.setProperty("class", "sectionLabel")

        heat_cap_spin = QDoubleSpinBox()
        heat_cap_spin.setSuffix(" J/kg°C")
        heat_cap_spin.setDecimals(2)
        heat_cap_spin.setMinimum(0.01)
        heat_cap_spin.setMaximum(9999.99)
        heat_cap_spin.setSingleStep(0.01)
        heat_cap_spin.setValue(0.40)
        heat_cap_spin.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        heat_cap_spin.setFixedWidth(160)

        layout.addWidget(temp_label, 0, 0)
        layout.addWidget(temp_display, 0, 1)
        layout.addWidget(mass_label, 1, 0)
        layout.addWidget(mass_spin, 1, 1)
        layout.addWidget(heat_cap_label, 2, 0)
        layout.addWidget(heat_cap_spin, 2, 1)

        material_label = QLabel("Material")
        material_label.setProperty("class", "sectionLabel")

        material_combo = QComboBox()
        material_combo.setFixedWidth(160)
        material_combo.addItems(["Custom", "Copper", "Aluminum", "Iron", "Water"])

        heater_label = QLabel("Heater")
        heater_label.setProperty("class", "sectionLabel")

        heater_spin = QDoubleSpinBox()
        heater_spin.setSuffix(" W")
        heater_spin.setDecimals(1)
        heater_spin.setRange(0.0, 5000.0)
        heater_spin.setSingleStep(10.0)
        heater_spin.setValue(0.0)
        heater_spin.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        heater_spin.setFixedWidth(160)

        layout.addWidget(material_label, 3, 0)
        layout.addWidget(material_combo, 3, 1)
        layout.addWidget(heater_label, 4, 0)
        layout.addWidget(heater_spin, 4, 1)

        if side == "left":
            self.left_temp_display = temp_display
            self.left_mass_spin = mass_spin
            self.left_heat_cap_spin = heat_cap_spin
            self.left_material_combo = material_combo
            self.left_heater_spin = heater_spin
            self.left_material_combo.currentTextChanged.connect(self.left_material_changed)
        else:
            self.right_temp_display = temp_display
            self.right_mass_spin = mass_spin
            self.right_heat_cap_spin = heat_cap_spin
            self.right_material_combo = material_combo
            self.right_heater_spin = heater_spin
            self.right_material_combo.currentTextChanged.connect(self.right_material_changed)

        return layout

    def left_material_changed(self):
        materials = {
            "Copper": 385.0,
            "Aluminum": 900.0,
            "Iron": 450.0,
            "Water": 4184.0}
        
        mat = self.left_material_combo.currentText()
        if mat in materials:
            self.left_heat_cap_spin.setValue(materials[mat])
            self.left_heat_cap_spin.setEnabled(False)
        else:
            self.left_heat_cap_spin.setEnabled(True)

    def right_material_changed(self):
        materials = {
            "Copper": 385.0,
            "Aluminum": 900.0,
            "Iron": 450.0,
            "Water": 4184.0}
        
        mat = self.right_material_combo.currentText()
        if mat in materials:
            self.right_heat_cap_spin.setValue(materials[mat])
            self.right_heat_cap_spin.setEnabled(False)
        else:
            self.right_heat_cap_spin.setEnabled(True)

    def left_temperature_changed(self):
        temp = self.left_slider.value()
        self.left_temp_display.setText(f"{temp:.1f} °C")
        red1 = int((temp / 200) * 255)
        red2 = int((self.right_slider.value() / 200) * 255)
        self.body1.setStyleSheet(f"background-color: rgb({red1}, 0, 0);")
        self.conducting_bar.setStyleSheet(f"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 rgb({red1}, 0, 0), stop:1 rgb({red2}, 0, 0));")

    def right_temperature_changed(self):
        temp = self.right_slider.value()
        self.right_temp_display.setText(f"{temp:.1f} °C")
        red1 = int((self.left_slider.value() / 200) * 255)
        red2 = int((temp / 200) * 255)
        self.body2.setStyleSheet(f"background-color: rgb({red2}, 0, 0);")
        self.conducting_bar.setStyleSheet(f"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 rgb({red1}, 0, 0), stop:1 rgb({red2}, 0, 0));")
    
    def start_stop_button_method(self):
        if self.start_button.isChecked():
            self.start_button.setText("Stop")
            self.left_body = Body(
                self.left_mass_spin.value(),
                self.left_heat_cap_spin.value(),
                self.left_slider.value())
            self.right_body = Body(
                self.right_mass_spin.value(),
                self.right_heat_cap_spin.value(),
                self.right_slider.value())
            self.current_time = 0
            self.time_history = [0]
            self.body1_temp_history = [self.left_body.T]
            self.body2_temp_history = [self.right_body.T]
            self.timer.start()
        else:
            self.start_button.setText("Start")
            self.timer.stop()
            self.left_slider.setValue(200)
            self.right_slider.setValue(0)
            self.left_temperature_changed()
            self.right_temperature_changed()

    def timer_method(self):
        k = self.conductivity_spin.value()
        Q = k * (self.left_body.T - self.right_body.T) * self.dt
        Q_heater1 = self.left_heater_spin.value() * self.dt
        Q_heater2 = self.right_heater_spin.value() * self.dt

        T1 = self.left_body.heat_adding(-Q + Q_heater1)
        T2 = self.right_body.heat_adding(Q + Q_heater2)

        self.current_time += self.dt
        self.time_history.append(self.current_time)
        self.body1_temp_history.append(T1)
        self.body2_temp_history.append(T2)

        self.left_slider.blockSignals(True)
        self.right_slider.blockSignals(True)
        self.left_slider.setValue(round(T1))
        self.right_slider.setValue(round(T2))
        self.left_slider.blockSignals(False)
        self.right_slider.blockSignals(False)

        self.left_temp_display.setText(f"{T1:.1f} °C")
        self.right_temp_display.setText(f"{T2:.1f} °C")

        red1 = int((T1 / 200) * 255)
        red2 = int((T2 / 200) * 255)
        if red1 > 255:
            red1 = 255
        if red2 > 255:
            red2 = 255

        self.body1.setStyleSheet(f"background-color: rgb({red1}, 0, 0);")
        self.body2.setStyleSheet(f"background-color: rgb({red2}, 0, 0);")
        self.conducting_bar.setStyleSheet(f"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 rgb({red1}, 0, 0), stop:1 rgb({red2}, 0, 0));")

        if abs(T1 - T2) < 0.05:
            self.timer.stop()
            self.show_equilibrium_results()
            self.start_button.setChecked(False)

    def show_equilibrium_results(self):
        results = (
            f"Body 1\n"
            f"Mass: {self.left_body.mass:.2f} kg\n"
            f"Material: {self.left_material_combo.currentText()}\n"
            f"Specific heat (c): {self.left_body.C:.2f} J/kg°C\n"
            f"Heater: {self.left_heater_spin.value():.1f} W\n"
            f"Final temperature: {self.left_body.T:.2f} °C\n\n"
            f"Body 2\n"
            f"Mass: {self.right_body.mass:.2f} kg\n"
            f"Material: {self.right_material_combo.currentText()}\n"
            f"Specific heat (c): {self.right_body.C:.2f} J/kg°C\n"
            f"Heater: {self.right_heater_spin.value():.1f} W\n"
            f"Final temperature: {self.right_body.T:.2f} °C"
        )
        QMessageBox.information(self, "Equilibrium Results", results)
    

    def open_graph_window(self):
        self.graph_window.show()
        self.graph_window.raise_()
        self.graph_window.activateWindow()

    def open_about_window(self):
        self.about_window.show()
        self.about_window.raise_()
        self.about_window.activateWindow()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())
