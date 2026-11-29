import sys

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QApplication,
    QDoubleSpinBox,
    QGridLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QSizePolicy,
    QSlider,
    QVBoxLayout,
    QWidget,
)
from Graphs import GraphsWindow
from Body import Body
from About import AboutWindow


class HeatTransfer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.graphs_window = GraphsWindow(self)

        self.counter = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.body_l_temp_his = []
        self.body_r_temp_his = []
        self.time_his = []

        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")

        self.central_widget = QWidget()
        self.layout = QGridLayout(self.central_widget)
        self.layout.setContentsMargins(12, 12, 12, 12)
        self.layout.setHorizontalSpacing(0)
        self.layout.setVerticalSpacing(8)
        self.layout.setColumnMinimumWidth(1, 12)
        self.layout.setColumnMinimumWidth(5, 12)
        self.layout.setColumnStretch(3, 1)

        self.left_slider = QSlider(Qt.Orientation.Vertical)
        self.left_slider.setRange(0, 200)
        self.left_slider.setFixedHeight(270)

        self.left_label = QLabel()
        self.left_label.setFixedHeight(270)
        self.left_label.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed,
        )
        self.left_label.setStyleSheet(
            "border: 2px solid grey; "
            "background-color: rgb(0, 0, 0);"
        )     
        self.left_slider.valueChanged.connect(self.left_update)

        self.connector = QLabel()
        self.connector.setFixedHeight(12)
        self.connector.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed,
        )
        self.connector.setStyleSheet("background-color: grey;")

        self.right_label = QLabel()
        self.right_label.setFixedHeight(270)
        self.right_label.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed,
        )
        self.right_label.setStyleSheet(
            "border: 2px solid grey; "
            "background-color: rgb(0, 0, 0);"
        )

        self.right_slider = QSlider(Qt.Orientation.Vertical)
        self.right_slider.setRange(0, 200)
        self.right_slider.setFixedHeight(270)
        self.right_slider.valueChanged.connect(self.right_update)

        self.conductivity_label = QLabel("Conductivity")
        self.conductivity_spinbox = QDoubleSpinBox()
        self.conductivity_spinbox.setButtonSymbols(
            QDoubleSpinBox.ButtonSymbols.NoButtons
        )
        self.conductivity_spinbox.setSuffix(" J/s°C")
        self.conductivity_spinbox.setMinimumWidth(90)
        self.conductivity_spinbox.setRange(0.1,1000)
        self.conductivity_spinbox.setValue(1)

        self.connector_layout = QVBoxLayout()
        self.connector_layout.setContentsMargins(0, 0, 0, 0)
        self.connector_layout.addStretch()
        self.connector_layout.addWidget(
            self.conductivity_label,
            alignment=Qt.AlignmentFlag.AlignCenter,
        )
        self.connector_layout.addWidget(
            self.conductivity_spinbox,
            alignment=Qt.AlignmentFlag.AlignCenter,
        )
        self.connector_layout.addSpacing(12)
        self.connector_layout.addWidget(self.connector)
        self.counter_label = QLabel("")
        self.counter_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.connector_layout.addWidget(self.counter_label)
        self.connector_layout.addStretch()

        self.layout.addWidget(self.left_slider, 0, 0)
        self.layout.addWidget(self.left_label, 0, 2)
        self.layout.addLayout(self.connector_layout, 0, 3)
        self.layout.addWidget(self.right_label, 0, 4)
        self.layout.addWidget(self.right_slider, 0, 6)

        self.left_temp_label = QLabel("Temp.")
        self.left_temp_label.setAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )
        self.left_temp_label.setContentsMargins(0, 0, 6, 0)
        self.left_temp_spinbox = QDoubleSpinBox()
        self.left_temp_spinbox.setRange(0, self.left_slider.maximum())
        self.left_temp_spinbox.setMinimumWidth(90)
        self.left_temp_spinbox.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        self.left_temp_spinbox.setReadOnly(True)
        self.left_temp_spinbox.setStyleSheet("background-color: lightgrey")
        self.left_temp_spinbox.setSuffix(" °C")
        self.layout.addWidget(self.left_temp_label, 1, 1)
        self.layout.addWidget(self.left_temp_spinbox, 1, 2)

        self.right_temp_label = QLabel("Temp.")
        self.right_temp_label.setAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
        )
        self.right_temp_label.setContentsMargins(6, 0, 0, 0)
        self.right_temp_spinbox = QDoubleSpinBox()
        self.right_temp_spinbox.setRange(0, self.right_slider.maximum())
        self.right_temp_spinbox.setMinimumWidth(90)
        self.right_temp_spinbox.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        self.right_temp_spinbox.setReadOnly(True)
        self.right_temp_spinbox.setStyleSheet("background-color: lightgrey")
        self.right_temp_spinbox.setSuffix(" °C")
        self.layout.addWidget(self.right_temp_label, 1, 5)
        self.layout.addWidget(self.right_temp_spinbox, 1, 4)

        self.left_mass_label = QLabel("Mass")
        self.left_mass_label.setAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )
        self.left_mass_label.setContentsMargins(0, 0, 6, 0)
        self.left_mass_spinbox = QDoubleSpinBox()
        self.left_mass_spinbox.setMinimumWidth(90)
        self.left_mass_spinbox.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        self.left_mass_spinbox.setSuffix(" kg")
        self.left_mass_spinbox.setRange(0.01,100)
        self.left_mass_spinbox.setValue(10)
        self.layout.addWidget(self.left_mass_label, 2, 1)
        self.layout.addWidget(self.left_mass_spinbox, 2, 2)

        self.right_mass_label = QLabel("Mass")
        self.right_mass_label.setAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
        )
        self.right_mass_label.setContentsMargins(6, 0, 0, 0)
        self.right_mass_spinbox = QDoubleSpinBox()
        self.right_mass_spinbox.setMinimumWidth(90)
        self.right_mass_spinbox.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        self.right_mass_spinbox.setSuffix(" kg")
        self.right_mass_spinbox.setRange(0.01,100)
        self.right_mass_spinbox.setValue(10)
        self.layout.addWidget(self.right_mass_label, 2, 5)
        self.layout.addWidget(self.right_mass_spinbox, 2, 4)

        self.left_shc_label = QLabel("SHC")
        self.left_shc_label.setAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )
        self.left_shc_label.setContentsMargins(0, 0, 6, 0)
        self.left_shc_spinbox = QDoubleSpinBox()
        self.left_shc_spinbox.setMinimumWidth(90)
        self.left_shc_spinbox.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        self.left_shc_spinbox.setSuffix(" J/kg°C")
        self.left_shc_spinbox.setRange(0.1,10000)
        self.left_shc_spinbox.setValue(0.4)
        self.layout.addWidget(self.left_shc_label, 3, 1)
        self.layout.addWidget(self.left_shc_spinbox, 3, 2)

        self.right_shc_label = QLabel("SHC")
        self.right_shc_label.setAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
        )
        self.right_shc_label.setContentsMargins(6, 0, 0, 0)
        self.right_shc_spinbox = QDoubleSpinBox()
        self.right_shc_spinbox.setMinimumWidth(90)
        self.right_shc_spinbox.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        self.right_shc_spinbox.setSuffix(" J/kg°C")
        self.right_shc_spinbox.setRange(0.1,10000)
        self.right_shc_spinbox.setValue(0.4)
        self.layout.addWidget(self.right_shc_label, 3, 5)
        self.layout.addWidget(self.right_shc_spinbox, 3, 4)

        self.timer_button = QPushButton("Start")
        self.timer_button.setFixedWidth(120)
        self.timer_button.setCheckable(True)
        self.layout.addWidget(
            self.timer_button,
            1,
            3,
            alignment=Qt.AlignmentFlag.AlignCenter,
        )
        self.timer_button.clicked.connect(self.toggle_timer)

        self.graphs_button = QPushButton("Graphs")
        self.graphs_button.setFixedWidth(120)
        self.layout.addWidget(
            self.graphs_button,
            2,
            3,
            alignment=Qt.AlignmentFlag.AlignCenter,
        )
        self.graphs_button.clicked.connect(self.graphs_show)

        self.about_button = QPushButton("About")
        self.about_button.setFixedWidth(72)
        self.layout.addWidget(
            self.about_button,
            3,
            3,
            alignment=Qt.AlignmentFlag.AlignCenter,
        )
        self.about_window = AboutWindow()
        self.about_button.clicked.connect(self.about_window.show)

        self.setCentralWidget(self.central_widget)
        self.resize(600, 450)
    
    def left_update(self):
        self.left_label.setStyleSheet(
            "border: 2px solid grey;"
            f"background-color: rgb({round((self.left_slider.value()/200)*255)}, 0, 0)"
            )
        self.left_temp_spinbox.setValue(self.left_slider.value())
    
    def right_update(self):
        self.right_label.setStyleSheet(
            "border: 2px solid grey;"
            f"background-color: rgb({round((self.right_slider.value()/200)*255)}, 0, 0);"
            )
        self.right_temp_spinbox.setValue(self.right_slider.value())

    def graphs_show(self):
        self.graphs_window.update_info(
            self.body_l_temp_his,
            self.body_r_temp_his,
            self.time_his,
        )
        self.graphs_window.show()



    def toggle_timer(self, running: bool):
        if running:
            self.counter = 0
            self.body_l_temp_his.clear()
            self.body_r_temp_his.clear()
            self.time_his.clear() 
            self.timer.start(100)
            self.timer_button.setText('Stop')
            self.body_l = Body(
                mass= self.left_mass_spinbox.value(),
                shc= self.left_shc_spinbox.value(),
                temperature= self.left_temp_spinbox.value()
                )

            self.body_r = Body(
                mass= self.right_mass_spinbox.value(),
                shc= self.right_shc_spinbox.value(),
                temperature= self.right_temp_spinbox.value()
                )
        else:
            self.timer.stop()
            self.counter_label.setText(f"Time ran: {self.counter} (s)")
            self.timer_button.setText('Start')
        
    def timer_method(self):
        self.counter += 1
        self.counter_label.setText(f"Running: {self.counter} (s)")

        sigma = self.conductivity_spinbox.value()

        i_l = sigma * (self.body_r.temp - self.body_l.temp)
        i_r = sigma * (self.body_l.temp - self.body_r.temp)

        q_l = i_l * 1
        q_r = i_r * 1

        new_l_temp = self.body_l.add_heat(q_l)
        self.left_slider.setValue(round(new_l_temp))
        self.left_temp_spinbox.setValue(new_l_temp)
        self.body_l_temp_his.append(new_l_temp)

        new_r_temp = self.body_r.add_heat(q_r)
        self.right_slider.setValue(round(new_r_temp))
        self.right_temp_spinbox.setValue(new_r_temp)
        self.body_r_temp_his.append(new_r_temp)

        self.time_his.append(self.counter)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())
