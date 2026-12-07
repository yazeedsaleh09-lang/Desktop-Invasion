from PySide6.QtWidgets import QApplication, QLabel
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap
from PySide6.QtGui import QPixmap, QTransform

app = QApplication([])
pixmap = QPixmap("assets/sprites/patrick_idle.png")
pixmap = pixmap.scaled(
    100, 100,
    Qt.AspectRatioMode.KeepAspectRatio
)

character = QLabel()
character.setPixmap(pixmap)

character.setWindowFlag(Qt.WindowType.FramelessWindowHint)
character.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint)
character.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

character.move(900, 300)
character.show()
screen_width = app.primaryScreen().availableGeometry().width()
character_width = character.width()
screen_height = app.primaryScreen().availableGeometry().height()
character_height = character.height()
speed = 5
vertical_speed = 0
gravity = 1
def walk():
    global speed
    global vertical_speed

    x = character.x() + speed
    vertical_speed += gravity
    y = character.y() + vertical_speed
    
    boundar_width = screen_width - character_width
    boundar_height = screen_height - character_height

    flipped_pixmap = pixmap.transformed(QTransform().scale(-1, 1))
    if x > boundar_width or x < 0:
        speed = -1 * speed
        
    if speed >= 0:
        character.setPixmap(pixmap)
    else:
        character.setPixmap(flipped_pixmap)

    if y >= boundar_height:
        y = boundar_height
        vertical_speed = 0
    if ((x <= boundar_width) and (x >= 0)) and ((y <= boundar_height) and (y >= 0)):
            character.move(x,y) 
   
def jump(event):
    global vertical_speed
    y = character.y()
    boundar_height = screen_height - character_height
    if (boundar_height - y) == 0:
        vertical_speed = -15


character.mousePressEvent = jump

   

timer = QTimer()
timer.timeout.connect(walk)
timer.start(20)

app.exec()
