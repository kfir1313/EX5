import sys
import os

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
    def __init__(self, main_window = None):
        super().__init__()

        self.main_window = main_window
        self.body1 = [1,2,3,4,5,6,7,8,9]
        self.body2 = [9,8,7,6,5,4,3,2,1]
        self.time = [1,2,3,4,5,6,7,8,9]

        self.setWindowTitle("Graphs")

        window_background = self.palette().color(QPalette.ColorRole.Window).name()
        self.fig, self.ax = plt.subplots(1,1)
        self.fig.set_facecolor(window_background)
        self.ax.set_facecolor("white")
        self.canvas = FigureCanvasQTAgg(self.fig)
        self.canvas.setFixedSize(500, 350)

        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.fig.tight_layout()

        self.body_combo_box = QComboBox()
        self.body_combo_box.addItems(["Body 1", "Body 2"])
        self.body_combo_box.setFixedWidth(120)

        self.draw_button = QPushButton("Draw")
        self.draw_button.setFixedWidth(120)
        self.draw_button.clicked.connect(self.draw_graph)

        self.clear_button = QPushButton("Clear")
        self.clear_button.setFixedWidth(120)
        self.clear_button.clicked.connect(self.clear_graph)

        self.clear_all_button = QPushButton("Clear All")
        self.clear_all_button.setFixedWidth(120)
        self.clear_all_button.clicked.connect(self.clear_all)

        self.export_button = QPushButton("Export to CSV")
        self.export_button.setFixedWidth(120)
        self.export_button.clicked.connect(self.export_csv)

        controls_layout = QVBoxLayout()
        controls_layout.setContentsMargins(0, 0, 0, 0)
        controls_layout.addWidget(self.body_combo_box)
        controls_layout.addSpacing(8)

        draw_widget = QWidget()
        draw_layout = QVBoxLayout(draw_widget)
        draw_layout.setContentsMargins(0, 0, 0, 0)
        draw_layout.addWidget(self.draw_button)
        controls_layout.addWidget(draw_widget)

        clear_widget = QWidget()
        clear_layout = QVBoxLayout(clear_widget)
        clear_layout.setContentsMargins(0, 0, 0, 0)
        clear_layout.addWidget(self.clear_button)
        controls_layout.addWidget(clear_widget)

        clear_all_widget = QWidget()
        clear_all_layout = QVBoxLayout(clear_all_widget)
        clear_all_layout.setContentsMargins(0, 0, 0, 0)
        clear_all_layout.addWidget(self.clear_all_button)
        controls_layout.addWidget(clear_all_widget)

        export_widget = QWidget()
        export_layout = QVBoxLayout(export_widget)
        export_layout.setContentsMargins(0, 0, 0, 0)
        export_layout.addWidget(self.export_button)
        controls_layout.addWidget(export_widget)

        controls_layout.addStretch()

        controls_widget = QWidget()
        controls_widget.setLayout(controls_layout)

        layout = QHBoxLayout()
        layout.addWidget(self.canvas)
        layout.addWidget(controls_widget)

        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

    def update_info(self, body1, body2, time):
        self.body1 = body1
        self.body2 = body2
        self.time = time

        print(len(body1),len(body2),len(time))

    def draw_graph(self):
        temperatures = []
        if self.body_combo_box.currentIndex() == 0:
            temperatures = self.body1
        elif self.body_combo_box.currentIndex() == 1:
            temperatures = self.body2

        self.ax.plot(
            self.time,
            temperatures,
            label=self.body_combo_box.currentText(),
        )
        self.ax.autoscale_view()
        self.update_legend()
        self.canvas.draw_idle()

    def clear_graph(self):
        selected_body = self.body_combo_box.currentText()
        for line in list(self.ax.get_lines()):
            if line.get_label() == selected_body:
                line.remove()
        self.update_legend()
        self.canvas.draw_idle()

    def clear_all(self):
        for line in list(self.ax.get_lines()):
            line.remove()
        self.update_legend()
        self.canvas.draw_idle()

    def update_legend(self):
        if self.ax.get_legend():
            self.ax.get_legend().remove()
        if self.ax.lines:
            self.ax.legend()

    def export_csv(self):
        with open('graphs_data.csv','w') as f:
            f.write('time,temp 1,temp 2\n')
            for row in range(len(self.time)):
                f.write(f'{self.time[row]},{round(self.body1[row],3)},{round(self.body2[row],3)}\n')
        os.startfile('graphs_data.csv')


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GraphsWindow()
    window.show()
    sys.exit(app.exec())