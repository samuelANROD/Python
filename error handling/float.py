#tratamento de erro paar valores float

while True:
    try:
        height = float(input("digite sua altura: "))

        #só para verificar se a altura é maior que zero e positiva
        if height <= 0:
            raise ValueError("sua altura deve ser positiva")

        print(f"Height: {height}")
        break
    
    #mesmo esquema ele captura valores que são contra o float se digitar valor int ou string aqui
    except ValueError as error:
        print(f"Error: {error}")