import sys 
import random
from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPainter, QColor, QRadialGradient



app = QApplication(sys.argv)
SCREENGEOMETRY = QApplication.primaryScreen().availableGeometry()
SCREENHEIGHT = SCREENGEOMETRY.height() 
SCREENWIDTH = SCREENGEOMETRY.width()



class flame:
    def __init__(self, y = -50):
        self.x = random.randint(0, SCREENWIDTH)
        self.y = -50
        self.color = QColor(random.randint(0, 0), random.randint(50, 150), random.randint(200, 255), 140)
        self.size = random.randint(15, 50)
        self.radius = self.size / 2
        self.speed = random.randint(2, 5)

    def draw(self, painter):
        gradient = QRadialGradient(self.x + self.radius, self.y + self.radius, self.radius)
        gradient.setColorAt(0.0, QColor(255, 255, 255, 200))
        gradient.setColorAt(0.5, self.color)
        gradient.setColorAt(1.0, QColor(0, 0, 0, 0))
        painter.setPen(Qt.NoPen)
        painter.setBrush(gradient)
        painter.drawEllipse(self.x, self.y, self.size, self.size)



class TransparentWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.Window | Qt.WindowStaysOnTopHint | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.showFullScreen()

        self.timer = QTimer()
        self.timer.timeout.connect(self.animate)
        self.timer.start(16)

        self.flamelist = []
        self.counter = 0
        self.toSmall = 0

    
    def animate(self):
        flameLength = len(self.flamelist)
        if flameLength < 100:
            for i in range(100 - flameLength):
                self.flamelist.append(flame())
        for each in self.flamelist:
            each.y += each.speed
            if self.counter >= 5:
                each.size -= 1
                each.radius -= 0.5
        self.flamelist = [each for each in self.flamelist if each.radius > 0 and each.size > 0 and each.y < self.height()]
        if self.counter >= 5:
            self.counter = 0
        self.counter += 1
        self.update() 
        

    def paintEvent(self, event):
        painter = QPainter(self)
        for each in self.flamelist:
            each.draw(painter)


    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            QApplication.quit()





if __name__ == "__main__":
    window = TransparentWindow()
    sys.exit(app.exec_())