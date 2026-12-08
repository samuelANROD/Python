import matplotlib
matplotlib.use("QtAgg")
import matplotlib.pyplot as plt
import numpy as np

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
plt.scatter(x, y, color = 'hotpink')

x = np.array([2,2,8,1,15,8,12,9,7,3,11,4,7,14,12])
y = np.array([100,105,84,105,90,99,90,95,94,100,79,112,91,80,85])
plt.scatter(x, y, color = '#88c999')

plt.colorbar()

plt.show()
#========================================================================================
#COLORS
#3Name 		  	Reverse
#Accent 		Accent_r
#Blues 		  	Blues_r
#BrBG 		  	BrBG_r
#BuGn 		  	BuGn_r
#BuPu 		  	BuPu_r
#CMRmap 		CMRmap_r
#Dark2 		  	Dark2_r
#GnBu 		  	GnBu_r
#Greens 		Greens_r
#Greys 		  	Greys_r
#OrRd 		  	OrRd_r
#Oranges 		Oranges_r
#PRGn 		  	PRGn_r
#Paired 		Paired_r
#Pastel1 		Pastel1_r
#Pastel2 		Pastel2_r
#PiYG 		  	PiYG_r
#PPuOr 		  	PuOr_r
#PuRd 		  	PuRd_r
#Purples 		Purples_r
#RdBu 		  	RdBu_r
#RdGy 		  	RdGy_r
#RdPu 		  	RdPu_r
#RdYlBu 		RdYlBu_r
#RdYlGn 		RdYlGn_r
#Reds 		  	Reds_r
#Set1 		  	Set1_r
#Set2 		  	Set2_r
#Set3 		  	Set3_r
#Spectral 		Spectral_r
#Wistia 		Wistia_r
#YlGn 		  	YlGn_r
#YlGnBu 		YlGnBu_r
#YlOrBr 		YlOrBr_r
#YlOrRd       	YlOrRd_r
#afmhot 		afmhot_r
#autumn 		autumn_r
#binary 		binary_r
#bone 		  	bone_r
#brg 		  	brg_r
#bwr 		  	bwr_r
#cividis 		cividis_r
#cool 		  	cool_r
#coolwarm 		coolwarm_r
#copper 		copper_r
#cubehelix 		cubehelix_r
#flag 		  	flag_r
#gist_earth 	gist_earth_r
#gist_gray 		gist_gray_r
#gist_heat 		gist_heat_r
#gist_ncar 		gist_ncar_r
#gist_rainbow 	gist_rainbow_r
#gist_stern     gist_stern_r
#gist_yarg 		gist_yarg_r
#gnuplot 		gnuplot_r
#gnuplot2 		gnuplot2_r
#gray 		  	gray_r
#hot 		  	hot_r
#hsv 		  	hsv_r
#inferno 		inferno_r
#jet 		  	jet_r
#magma 		  	magma_r
#nipy_spectral 	nipy_spectral_r
#ocean 		  	ocean_r
#pink 		  	pink_r
#plasma 		plasma_r
#prism 		  	prism_r
#rainbow 		rainbow_r
#seismic 		seismic_r
#spring 		spring_r
#summer 		summer_r
#tab10 		  	tab10_r
#tab20 		  	tab20_r
#tab20b 		 tab20b_r
#tab20c 		 tab20c_r
#terrain 		 terrain_r
#twilight 		 twilight_r
#twilight_shifted twilight_shifted_r
#viridis 		  viridis_r
#winter