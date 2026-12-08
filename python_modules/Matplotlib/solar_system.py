import matplotlib
matplotlib.use("QtAgg")
import matplotlib.pyplot as plt
import numpy as np

sun_x = np.array([0])
sun_y = np.array([0])
size_s = np.array([1000])
plt.scatter(sun_x, sun_y, s=size_s, color="yellow")

mercury_x = np.array([2.5])
mercury_y = np.array([0.8])
size_me = np.array([35])
plt.scatter(mercury_x, mercury_y, s=size_me, color="grey")

venus_x = np.array([0.5])
venus_y = np.array([4])
size_ve = np.array([55])
plt.scatter(venus_x, venus_y, s=size_ve, color="orange")

earth_x = np.array([-4.5])
earth_y = np.array([2.5])
size_ea = np.array([65])
plt.scatter(earth_x, earth_y, s=size_ea, color="blue")

mars_x = np.array([-5.5])
mars_y = np.array([-3])
size_ma = np.array([45])
plt.scatter(mars_x, mars_y, s=size_ma, color="red")

jupiter_x = np.array([-2.5])
jupiter_y = np.array([-8])
size_ju = np.array([350])
plt.scatter(jupiter_x, jupiter_y, s=size_ju, color="sandybrown")

saturn_x = np.array([6])
saturn_y = np.array([-9])
size_sa = np.array([280])
plt.scatter(saturn_x, saturn_y, s=size_sa, color="goldenrod")

uranus_x = np.array([11])
uranus_y = np.array([-3])
size_ur = np.array([140])
plt.scatter(uranus_x, uranus_y, s=size_ur, color="lightblue")

neptune_x = np.array([10])
neptune_y = np.array([6])
size_ne = np.array([135])
plt.scatter(neptune_x, neptune_y, s=size_ne, color="darkblue")

plt.xlim(-14, 14)
plt.ylim(-14, 14)

plt.gca().set_aspect("equal")
plt.axis("off")

plt.show()