import numpy as np
import pyqtgraph as pg
from pyqtgraph.Qt import QtWidgets, QtCore

app = QtWidgets.QApplication([])

plot = pg.plot()
plot.setAspectLocked()

line = plot.plot(pen=pg.mkPen('g', width=3))

angle = 0

def update():
    global angle

    angle += 2

    theta = np.radians(angle)

    x = [0, 100*np.cos(theta)]
    y = [0, 100*np.sin(theta)]

    line.setData(x, y)


timer = QtCore.QTimer()
timer.timeout.connect(update)
timer.start(16)

app.exec()