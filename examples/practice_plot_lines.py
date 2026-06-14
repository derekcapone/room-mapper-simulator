import numpy as np
import pyqtgraph as pg
from pyqtgraph import ScatterPlotItem
from pyqtgraph.Qt import QtWidgets


class PlotHandler:
    def __init__(self):
        self.plot = pg.plot()
        self.plot.setAspectLocked()
        
        # Initialize line object list
        self.lines = []
        
        # Initialize individual points
        self.individual_points = ScatterPlotItem(size=3, brush='r')
        self.plot.addItem(self.individual_points)
        self.individual_points_data = np.empty(shape=(0, 2))

    def add_absolute_line(self, start_point: Coordinate, end_point: Coordinate):
        """
        Adds a straight line between two absolute coordinates on the graph

        Args:
            start_point (Coordinate): (X, Y) coordinates for start point of line
            end_point (Coordinate): (X, Y) coordinates for end point of line
        """        
        x_start = float(start_point.x_coord)
        y_start = float(start_point.y_coord)
        
        x_end = float(end_point.x_coord)
        y_end = float(end_point.y_coord)
        
        line = self.plot.plot(pen=pg.mkPen('g', width=2))
        line.setData(
            [x_start, x_end],
            [y_start, y_end]
        )
        
        self.lines.append(line)  # Keep reference to new line
    
    
    def add_angled_line(self, origin: Coordinate, angle_deg: float, length: float):
        """
        Adds a line of provided length that starts at the provided origin and extends at provided angle for provided length
        Args:
            origin (Coordinate): Coordinate of origin of line
            angle_deg (float): Angle that line extends away from origin at (in degrees)
            length (float): Length of line
        """
        # Convert angle to rads
        theta = np.radians(angle_deg)
        
        # Find end point as an absolute coordinate, then add line
        x_end = origin.x_coord + length * np.cos(theta)
        y_end = origin.y_coord + length * np.sin(theta)
        end_coord = Coordinate(x_end, y_end)
        
        self.add_absolute_line(origin, end_coord)


    def add_individual_point(self, new_point: Coordinate):
        new_values = np.array([new_point.x_coord, new_point.y_coord], dtype=np.float64)
        
        self.individual_points_data = np.vstack((self.individual_points_data, new_values))
        self.individual_points.setData(self.individual_points_data[:, 0], self.individual_points_data[:, 1])
        

class Coordinate:
    def __init__(self, x_coord: float, y_coord: float):
        self.x_coord = float(x_coord)
        self.y_coord = float(y_coord)


if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    
    plot_handler = PlotHandler()
    plot_handler.add_absolute_line(Coordinate(-100, 200), Coordinate(100, 100))
    plot_handler.add_angled_line(Coordinate(25, 25), 90, 100)
    
    plot_handler.add_individual_point(Coordinate(10, 10))
    plot_handler.add_individual_point(Coordinate(15, 15))
    plot_handler.add_individual_point(Coordinate(20, 20))
    
    app.exec()
