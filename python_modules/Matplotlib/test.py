#matplotlib é uma biblioteca que serve para vizualizações matemáticas
import matplotlib
matplotlib.use("QtAgg")

import matplotlib.pyplot as plt
import numpy as np

xpoints = np.array([0, 5])
ypoints = np.array([0, 10])

plt.plot(xpoints, ypoints)
plt.show()
