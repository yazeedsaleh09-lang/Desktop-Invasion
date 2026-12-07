from PySide6.QtWidgets import QApplication, QLabel
from PySide6.QtCore import Qt, QTimer

app = QApplication([])

character = QLabel("-_-")

character.setWindowFlag(Qt.WindowType.FramelessWindowHint)
character.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint)
character.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

character.setStyleSheet("font-size: 100px;")
character.move(900, 140)
character.show()
screen_width = app.primaryScreen().geometry().width()
character_width = character.width()
screen_height = app.primaryScreen().geometry().height()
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

    if (x > boundar_width or x < 0):
        speed = -1 * speed
    if y >= boundar_height:
        y = boundar_height
        vertical_speed = 0
    if ((x <= boundar_width) and (x >= 0)) and ((y <= boundar_height) and (y >= 0)):
            character.move(x,y) 
   
    

   

timer = QTimer()
timer.timeout.connect(walk)
timer.start(20)

app.exec()
