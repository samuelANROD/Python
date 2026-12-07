#matplotlib é uma biblioteca que serve para vizualizações matemáticas
import matplotlib
matplotlib.use("QtAgg")

import matplotlib.pyplot as plt
import numpy as np

#teste generico
xpoints = np.array([0, 5])
ypoints = np.array([0, 10])

plt.plot(xpoints, ypoints)
plt.show()

#literalmente em formato de pontos
xpoints_1 = np.array([1, 8])
ypoints_2 = np.array([3, 10])

plt.plot(xpoints_1, ypoints_2, 'o')
plt.show()

#multiplos pontos
xpoints_3 = np.array([1, 2, 6, 8])
ypoints_3 = np.array([3, 8, 1, 10])

plt.plot(xpoints_3, ypoints_3)
plt.show()