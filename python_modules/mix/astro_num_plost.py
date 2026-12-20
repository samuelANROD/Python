# arquivo respónsavel por ter a junção de cada um dos conteudos numpy, astropy e matplolib

import numpy as np
import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename
from astropy.visualization import ZScaleInterval # usado no DS9

caminho = get_pkg_data_filename('tutorials/FITS-images/HorseHead.fits')
data = fits.getdata(caminho)

# limites de contraste
vmin_p, vmax_p = np.percentile(data, [1, 99]) #-> controlando contraste
# Isso é um padrão padrão na astronomia serve para realçar 
vmin_z, vmax_z = ZScaleInterval().get_limits(data) #-> padrão astronomico

fig, axs = plt.subplots(1, 4, figsize=(20, 5))

# dois jeitos de mostrar a mesma imagem
axs[0].imshow(data, cmap='viridis', origin='lower')
axs[0].set_title('linear (min/max)')

# aqui é mais padrão usado imagem
z = axs[1].imshow(data, cmap='inferno', origin='lower',
                    vmin=vmin_z, vmax=vmax_z)
axs[1].set_title('ZScale')
fig.colorbar(z, ax=axs[1])

# aqui é mais realçado mais forte
p = axs[2].imshow(data, cmap='inferno', origin='lower',
                    vmin=vmin_p, vmax=vmax_p)
axs[2].set_title('percentil')
fig.colorbar(p, ax=axs[2])

# histograma
axs[3].hist(data.ravel(), bins=200, log=True)
axs[3].axvline(np.median(data), color='red', label='mediana')
axs[3].axvline(vmin_p, color='orange', ls='--', label='1% e 99%')
axs[3].axvline(vmax_p, color='orange', ls='--')
axs[3].set_xlabel('valor do pixel')
axs[3].legend()

plt.tight_layout()
plt.show()

# RESUMO
# fits.getdata(caminho): abre o FITS, pega o array da HDU 0 e fecha.
#
# Contraste: poucas estrelas muito brilhantes esticam a escala e a
# nebulosa fica cinza. A solução é cortar os extremos.
# np.percentile(data, [1, 99]): ignora o 1% mais escuro e o 1% mais claro.
# ZScaleInterval().get_limits(data): devolve (vmin, vmax) pensados para
# realçar o fundo do céu. É o padrão em astronomia.
#
# plt.subplots(1, 3, figsize=(15, 5)): fig é a janela inteira e axs é a
# lista de quadros (1 linha, 3 colunas). Desenho em cada um com axs[i].
#
# imshow(data, ...): desenha o array 2D como imagem.
# cmap='gray': paleta de cores, de preto a branco.
# origin='lower': põe o pixel (0,0) embaixo à esquerda (convenção FITS).
# vmin/vmax: abaixo de vmin fica preto, acima de vmax fica branco.
# Mesmos dados com vmin/vmax diferentes dão imagens muito diferentes.
#
# fig.colorbar(im, ax=...): barra que mostra qual valor é qual tom de cinza.
# Por isso guardo o imshow numa variável (im).
#
# hist(data.ravel(), bins=200, log=True): histograma dos pixels.
# ravel() achata o 2D em 1D, bins é o número de caixinhas e log=True
# usa escala log no eixo y para as estrelas raras aparecerem.
# O pico mostra o valor mais comum (fundo e nebulosa).
#
# axvline(x, color, ls, label): linha vertical no valor x.
# ls='--' é tracejada e label é o nome que aparece na legenda.
# set_title, set_xlabel e legend: título, nome do eixo e legenda.
#
# tight_layout(): ajusta os espaços. show(): abre a janela.