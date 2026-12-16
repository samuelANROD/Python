#tratamento de erros para valores inteiros

while True:
    try:
        age = int(input("digite sua idade: "))

        #sempre bom afirmar caso tiver um entrada que vai contra a lógica
        if age <= 0:
            raise ValueError("sua idade deve ser maior que zero e positiva")

        print(f"sua idade é: {age}.")
        break
    
    #mesmo esquema aqui pega o erro e exibe
    #se for digitado um valor que não seja inteiro 
    except ValueError:
        print("Error: Please enter a valid integer.")