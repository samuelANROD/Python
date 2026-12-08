import matplotlib
matplotlib.use("QtAgg")
import matplotlib.pyplot as plt
import numpy as np

x = np.array([1, 2, 3, 4, 5])
y = np.array([1, 2, 3, 1, 5])

#descrições de eixo como titulo entre outros

#aqui tem uma construção um pouco mais detalhada de um gráfico:
#fontes das descrições
font1 = {'family':'serif','color':'blue','size':20}
font2 = {'family':'serif','color':'darkred','size':15}

plt.title("graphic", fontdict = font1)
plt.xlabel(" axies x", fontdict = font2, loc = "right")
plt.ylabel(" axies y", fontdict = font2, loc = "top")

#grid = linhas que ficam atras do grafico
plt.grid(color = 'green', linestyle = '--', linewidth = 0.5)
plt.plot(x, y, marker = 'o', linestyle = 'dotted')
plt.show()