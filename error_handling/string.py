#tratamento de erro para string:

while True:
    try:
        name = input("Enter your name: ")

        #aqui verifica se existe conteudo alem dos espaços.
        #e gera um erro se caso a usuario deixar vazio.
        if not name.strip():
            raise ValueError("Name cannot be empty.")

        print(f"Hello, {name}!")
        break

    #aqui serve para captar o erro e exibir
    except ValueError as error:
        print(f"Error: {error}")