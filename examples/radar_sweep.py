import numpy as np
import pyqtgraph as pg
from pyqtgraph.Qt import QtWidgets, QtCore

app = QtWidgets.QApplication([])

plot = pg.plot()
plot.setAspectLocked()

theta = np.linspace(0,2*np.pi,200)

for r in [25,50,75,100]:
    plot.plot(r*np.cos(theta),
              r*np.sin(theta),
              pen='g')

scatter = pg.ScatterPlotItem(
    size=10,
    brush='g'
)

plot.addItem(scatter)

targets = np.random.uniform(-100,100,(20,2))
scatter.setData(targets[:,0],targets[:,1])

sweep = plot.plot(pen=pg.mkPen('g', width=2))

angle = 0


def update():
    global angle

    angle += 2

    theta = np.radians(angle)

    sweep.setData(
        [0,100*np.cos(theta)],
        [0,100*np.sin(theta)]
    )


timer = QtCore.QTimer()
timer.timeout.connect(update)
timer.start(16)

app.exec()