import numpy as np
import pyqtgraph as pg
from pyqtgraph.Qt import QtWidgets, QtCore

app = QtWidgets.QApplication([])

plot = pg.plot()
plot.setAspectLocked()

trail = []

curve = plot.plot(pen='g')

angle = 0


def update():
    global angle

    angle += 0.05

    x = 100*np.cos(angle)
    y = 100*np.sin(angle)

    trail.append((x,y))

    if len(trail) > 500:
        trail.pop(0)

    data = np.array(trail)

    curve.setData(
        data[:,0],
        data[:,1]
    )


timer = QtCore.QTimer()
timer.timeout.connect(update)
timer.start(16)

app.exec()