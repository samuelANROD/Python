import matplotlib
matplotlib.use("QtAgg")
import matplotlib.pyplot as plt
import numpy as np

#esse arquivo é mais uma cola aqui vai ter muita informação util de cores e estilos basicos
#essa fugura simples vai ser usada de molde
xpoints_1 = np.array([1, 8, 10])
ypoints_1 = np.array([3, 10, 3])

#marker ele permite que fique uma bolinha e um linha junto
plt.plot(xpoints_1, ypoints_1, marker = 'o') #<--------- bem aqui é um estilo 'o'
plt.show()

xpoints_2 = np.array([1, 8, 10])
ypoints_2 = np.array([3, 10, 3])

#mfc -> cor interior
#mec -> cor do contorno
#ms -> tamanho do marcador
#linewidth -> tamanho da linha
#linestyle -> autoexplicativo
plt.plot(xpoints_2, ypoints_2,  marker = 'o', ms = 15, mec = 'r', mfc = 'g', linestyle = 'dotted', linewidth = '10')
plt.show()

#plt.plot() pode ser usado quantas vezes quiser
#plt.show se for escrito uma vez sai um grafico se for escrito mais de uma vez sai mais gráficos
#========================================================================================
#MARKER REFERENCE
#'o' 	Circle
#'*' 	Star
#'.' 	Point
#',' 	Pixel
#'x' 	X
#'X' 	X (filled)
#'+' 	Plus
#'P' 	Plus (filled)
#'s' 	Square
#'D' 	Diamond
#'d' 	Diamond (thin)
#'p' 	Pentagon
#'H' 	Hexagon
#'h' 	Hexagon
#'v' 	Triangle Down
#'^' 	Triangle Up
#'<' 	Triangle Left
#'>' 	Triangle Right
#'1' 	Tri Down
#'2' 	Tri Up
#'3' 	Tri Left
#'4' 	Tri Right
#'|' 	Vline
#'_' 	Hline
#========================================================================================
#LINE REFERENCE
#'-' 	Solid line
#':' 	Dotted line
#'--' 	Dashed line
#'-.' 	Dashed/dotted line
#========================================================================================
#COLOR REFERENCE
#'r' 	Red
#'g' 	Green
#'b' 	Blue
#'c' 	Cyan
#'m' 	Magenta
#'y' 	Yellow
#'k' 	Black
#'w' 	White
#========================================================================================
#LINE STYLE
#'dotted' 	':'
#'dashed' 	'--'
#'dashdot' 	'-.'
#'None' 	'' or '

#LINE COLOR
#ver em color reference
