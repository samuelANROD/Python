# vou estudar aqui e demonstrar com um exemplo como mexer com imagens FITS em astropy usando o numpy

from astropy.io import fits
#aqui é onde fica os arquivos fits para tutorial
from astropy.utils.data import get_pkg_data_filename

# pegar um arquivo FITS real
caminho = get_pkg_data_filename('tutorials/FITS-images/HorseHead.fits') # -> pegando o caminho da imagem no pacote do astropy

# abrir o arquivo
with fits.open(caminho) as  hdul: # with fecha o arquivo sozinho depois
    hdul.info() # ele mostra varios tipos de informação primeira coisa a se fazer para entender o arquivo

    # criando variaveis que armazenam valores como header(etiqueta) e data(dados)
    hdu = hdul[0] 
    header = hdu.header
    data = hdu.data

# ler o header
print(header['NAXIS1'], header['NAXIS2'])
print(header['BITPIX'])
print(repr(header[:10])) # primeiros 10 cards

# os dados viram numpy
print(type(data), data.shape, data.dtype)
print(data.min(), data.max(), data.mean())

# RESUMO:
# ABRIR UM FITS
#   from astropy.io import fits
#   with fits.open(caminho) as hdul:   -> devolve uma HDUList
#   - HDUList funciona como uma lista: hdul[0], hdul[1]...
#   - O "with" fecha o arquivo sozinho no final.
#
# hdul.info()
#   - Primeiro comando ao abrir um arquivo novo.
#   - Mostra índice, nome, tipo, nº de cards, dimensões e formato.
#   - Ex. HorseHead.fits:
#       0 PRIMARY  PrimaryHDU  (891, 893)  int16   -> imagem
#       1 er.mask  TableHDU    1600R x 4C          -> tabela ASCII
#   - ATENÇÃO: info() mostra as dimensões na ordem do FITS (x, y)!
#
# HDU = header + data
#   hdu = hdul[0]
#   hdu.header  -> funciona como dicionário: header['NAXIS1']
#   hdu.data    -> já é um array NumPy (vale tudo da lição 1)
#
# HEADER
#   header['CHAVE']           -> valor do card
#   header.comments['CHAVE']  -> comentário do card
#   repr(header[:10])         -> primeiros 10 cards formatados
#
# PEGADINHA x/y
#   NAXIS1 = 891 (x, colunas) | NAXIS2 = 893 (y, linhas)
#   data.shape = (893, 891)   -> NumPy usa (y, x)
#   "FITS conta x primeiro, NumPy conta y primeiro."
#
# BITPIX -> dtype
#   8 = uint8 | 16 = int16 | 32 = int32
#   -32 = float32 | -64 = float64
#   ">i2" = int16 big-endian (">" é a ordem de bytes do FITS)
#
# ESTATÍSTICAS: data.min(), data.max(), data.mean()
#   HorseHead: min 3759 | max 22918 | média ~9831
# esses valores o que eles dizem:
# não são brilhos fisicos mas sim escuridão da placa fotografica depois de escaneada
# os valores 3759 -> são o céu escuro e a poeira do cavalo 
# o valor 22918 -> são as estrelas mais brilhantes 
# e a média de 9831 -> diz que a maior parte da imagem é fundo e nebulosa com poucos pontos de brilho
# os valores são relativos para cada imagem mas fica assim:
# min -> quanto maior seu valor siginifica que a parte mais escura tem valor alto
# max -> mesma coisa ele diz respeito da parte masi clara da imagem 
# mean -> a media da imagem se tiver perto do min é escura se tiver perto do max é clara
# escuro pode significar: poeira estelar, gases, fundo ...
# claro pode ser: estrela, planetas ...
# como eu disse depende do filtro 