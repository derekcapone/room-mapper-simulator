from PySide6.QtWidgets import QMainWindow, QApplication
from ui_generated.main_window import Ui_MainWindow
from ui_logic.room_painter_handler import RoomPainterHandler


class MainApplication(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.room_painter_tab = RoomPainterHandler()
        self.main_tab_widget.addTab(self.room_painter_tab, "Room Painter")


# Run the application
if __name__ == "__main__":
    app = QApplication([])
    window = MainApplication()
    window.show()
    app.exec()