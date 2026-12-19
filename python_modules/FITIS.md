## FITIS em python o que é uma imagem fitis?

- imagem fitis são usadas na astronomia desde 1981 
- a sua estrutura principal é o seguinde -header que descreve os dados, e data que são os dados em si que viram arrays em numpy 
- tipo de header - primary HDU sempre costuma ter a imagem principal, extensões podem ser outras imagens ou tabelas como BinTableHDU

- FITIS é como uma pasta com fichas e cada uma tem sua etiqueta e seus dados

- ALUGUMAS PALAVRAS CHAVES
SIMPLE: T indica que o arquivo segue o padrão FITS (é sempre a primeira linha).
BITPIX: o tipo dos pixels. 8, 16 e 32 são inteiros, -32 e -64 são float. É o dtype da lição 1!
NAXIS: número de dimensões (2 para imagem, 3 para cubo).
NAXIS1, NAXIS2: o tamanho de cada eixo. ⚠️ NAXIS1 é o eixo x (colunas), mas o NumPy mostra shape como (y, x). Então uma imagem com NAXIS1=800 e NAXIS2=600 vira shape (600, 800).
OBJECT: o que foi observado (ex.: “M31”).
DATE-OBS: data da observação.
EXPTIME: tempo de exposição.
TELESCOP / INSTRUME: telescópio e instrumento.
BUNIT: unidade dos pixels.
END: marca o fim do header
