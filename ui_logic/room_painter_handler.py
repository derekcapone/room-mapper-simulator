from PySide6.QtWidgets import QWidget
from ui_generated.room_painter_tab import Ui_RoomPainter

class RoomPainterHandler(QWidget, Ui_RoomPainter):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)