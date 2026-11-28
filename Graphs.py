import sys

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib import pyplot as plt
from PySide6.QtGui import QPalette
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QHBoxLayout,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class GraphsWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Graphs")

        window_background = self.palette().color(QPalette.ColorRole.Window).name()
        self.fig, self.ax = plt.subplots(1,1)
        self.fig.set_facecolor(window_background)
        self.ax.set_facecolor("white")
        self.canvas = FigureCanvasQTAgg(self.fig)
        self.canvas.setFixedSize(500, 350)

        # Replace these sample values with your time and temperature data.
        time_data = [0, 1, 2, 3, 4]
        temperature_data = [20, 24, 29, 27, 32]

        self.ax.plot(time_data, temperature_data, marker="o")
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.fig.tight_layout()

        self.body_combo_box = QComboBox()
        self.body_combo_box.addItems(["Body 1", "Body 2"])
        self.body_combo_box.setFixedWidth(120)

        self.draw_button = QPushButton("Draw")
        self.clear_button = QPushButton("Clear")
        self.export_button = QPushButton("Export to CSV")
        for button in (self.draw_button, self.clear_button, self.export_button):
            button.setFixedWidth(120)

        controls_layout = QVBoxLayout()
        controls_layout.setContentsMargins(0, 0, 0, 0)
        controls_layout.addWidget(self.body_combo_box)
        controls_layout.addSpacing(8)
        controls_layout.addWidget(self.draw_button)
        controls_layout.addWidget(self.clear_button)
        controls_layout.addWidget(self.export_button)
        controls_layout.addStretch()

        controls_widget = QWidget()
        controls_widget.setLayout(controls_layout)

        layout = QHBoxLayout()
        layout.addWidget(self.canvas)
        layout.addWidget(controls_widget)

        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GraphsWindow()
    window.show()
    sys.exit(app.exec())