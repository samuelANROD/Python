# nesse arquivo pretendo falar um pouco sobre numpy mais especificamente para imagens FITIS
# esse tipo de imagem é usada por astronomos para analisar dados 
# quando se trata de python muito comum usar o numpy para analisar os pixels que chegam nas imagens

#=====================================================================================================

# BASICO DE IMAGEM
# img.shape -> da dimensões como linhas e colunas (x, y) linha e coluna
# img.ndim -> da o numero de dimensões 
# img.dtype -> mostra o tipo do pixel isso importa porque somar inteiros podem estourar uma converção para float torna necessaria
# img.astype(float)... -> como converter os pixels para float
# img.size -> total de pixels

# INSDEXAÇÃO E FATIAMENTO
# img[x, y] -> pega um pixel em formato de coordenada
# img[100:200, 50:150] -> recorta uma região(bom para analisar coisas especificas como estrelas)
# img[::2, ::2] -> pega um pixel a cada dois (reduz a resolução da imagem)

# MASCARAS BOOLEANAS
# img > 100 -> devolve um array de True ou False do mesmo tamanho
# img[img > 1000] -> pega só pixels brilhantes
# np.isnan(img) acha pixels invalidos

# ESTATISTICAS 
# np.mean, mp.median, np.min, np.max, np.std -> para fazer média

# OPERAÇÃO VALORIZADAS 
# img * 2 ou img - np.median(img) opera muito mais rapido que for e é mais aconselhado

#fixação 
import numpy as np

import matplotlib.pyplot as plt

img = np.random.normal(100, 10, (500, 500)) #cria um matriz de 500x500 onde cada pixel vale em torno de 100 

#criando estrelas em lugares aleatórios
img[250:260, 240:250] += 500 
img[100:110, 100:110] += 500
img[390:400,  390:400] += 500

# média de uma estrela qualquer
star = img[100:110, 100:110]
print("star mean: ", np.mean(star))

mascara = img > 300 

# np.mean(img) soma todos os pixels e divide pelo total
# np.median(img) ordena todos os pixels e pega o do meio
# np.sum(img) conta quantos true existem
print(np.mean(img))
print(np.median(img))
print(np.sum(mascara))

plt.imshow(img, cmap='gray', origin='lower')
plt.colorbar()
plt.show()