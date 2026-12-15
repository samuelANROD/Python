import numpy as np
import matplotlib.pyplot as plt

# Gerando os valores de X
x = np.linspace(-10, 10, 500)

# Calculando os valores de Y
y = x ** 2

# Criando a figura e os eixos
fig, ax = plt.subplots(figsize=(8, 5))

# Desenhando a curva
ax.plot(x, y, color="blue", label="y = x²")

# Configurando o gráfico
ax.set_title("Entendendo curvas")
ax.set_xlabel("Valores de X")
ax.set_ylabel("Valores de Y")
ax.grid(True)
ax.legend()

# Exibindo o gráfico
plt.show()
