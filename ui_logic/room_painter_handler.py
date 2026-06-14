from PySide6.QtWidgets import QWidget
from ui_generated.room_painter_tab import Ui_RoomPainter

from ui_logic.room_painter_plot_handler import Coordinate

class RoomPainterHandler(QWidget, Ui_RoomPainter):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        self.room_plot_widget.add_absolute_line(Coordinate(-100, 200), Coordinate(100, 100))
        self.room_plot_widget.add_angled_line(Coordinate(25, 25), 90, 100)

        self.room_plot_widget.add_individual_point(Coordinate(10, 10))
        self.room_plot_widget.add_individual_point(Coordinate(15, 15))
        self.room_plot_widget.add_individual_point(Coordinate(20, 20))
