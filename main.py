# Fixed stopwatch
import sys
from PyQt5.QtWidgets import QApplication, QPushButton, QVBoxLayout, QWidget, QHBoxLayout, QLabel
from PyQt5.QtCore import QTimer, QTime, Qt

class stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.time = QTime(0,0,0,0)
        self.elapsed_time = QTime(0, 0, 0, 0)
        self.time_label = QLabel("00:00:00.00", self)
        self.start_button = QPushButton('Start', self)
        self.stop_button = QPushButton('Stop', self)
        self.reset_button = QPushButton('Reset', self)
        self.timer = QTimer(self)
        self.initUI()
        self.timer.timeout.connect(self.update_time)
    
    def initUI(self):
        self.setWindowTitle('Stopwatch')
        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)

        hbox = QHBoxLayout()
        hbox.addWidget(self.start_button)
        hbox.addWidget(self.stop_button)
        hbox.addWidget(self.reset_button)
        vbox.addLayout(hbox)

        self.setLayout(vbox)

        # Visual tweaks: light-blue background and larger fonts
        self.setStyleSheet("background-color: #ADD8E6; color: #000000;")
        self.time_label.setStyleSheet("font-size: 36px; font-weight: bold; color: #000000;")
        self.time_label.setAlignment(Qt.AlignCenter)
        self.start_button.setStyleSheet("font-size: 14px; padding: 8px; color: #000000;")
        self.stop_button.setStyleSheet("font-size: 14px; padding: 8px; color: #000000;")
        self.reset_button.setStyleSheet("font-size: 14px; padding: 8px; color: #000000;")

        # Connect signals
        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)
    def start(self):
        if not self.timer.isActive():
            self.timer.start(10)  

    def stop(self):
        if self.timer.isActive():
            self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.elapsed_time = QTime(0, 0, 0, 0)
        self.time_label.setText('00:00:00.00')

    def update_time(self):
        self.elapsed_time = self.elapsed_time.addMSecs(10)
        self.time_label.setText(f"{self.elapsed_time.hour():02d}:{self.elapsed_time.minute():02d}:{self.elapsed_time.second():02d}.{self.elapsed_time.msec()//10:02d}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = stopwatch()
    ex.show()
    sys.exit(app.exec_())