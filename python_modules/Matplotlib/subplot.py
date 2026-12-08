import matplotlib
matplotlib.use("QtAgg")
import matplotlib.pyplot as plt
import numpy as np

x = np.array([1, 2, 3, 4, 5])
y1 = np.array([1, 2, 3, 1, 5])
y2 = np.array([5, 4, 3, 2, 1])

#plt.subplot(rows, columns, index)

# Primeiro gráfico
plt.subplot(1, 2, 1)
plt.plot(x, y1, marker='o')
plt.title("Graphic 1")

# Segundo gráfico
plt.subplot(1, 2, 2)
plt.plot(x, y2, marker='o')
plt.title("Graphic 2")

plt.show()