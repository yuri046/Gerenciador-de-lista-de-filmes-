
# Recebe uma lista de filmes
# Itera sobre a lista de filmes e exibe cada filme cadastrado
def listar_filmes(lista_filmes):
    print('''
===============================
            Filmes
===============================''')
    
    for filme in lista_filmes:
        print(f'''\033[96m
Titulo: {filme["Titulo"]}
Sinopse: {filme["Sinopse"]}
Duração: {filme["Duração"]} min
Data de lançamento: {filme["Data de lançamento"]}
Data de cadastro: {filme["Data de cadastro"]}
_______________________________\033[0m''')


# Recebe uma lista de filmes marcado como favoritos
# Itera sobre a lista de favoritos e exibe cada filme marcado como favorito
#
def listar_favoritos(lista_favoritos):
    print('''
===============================
          Favoritos
===============================''')
    
    for filme in lista_favoritos:
        print(f'''\033[96m
Titulo: {filme["Titulo"]}
Sinopse: {filme["Sinopse"]}
Duração: {filme["Duração"]} min
Data de lançamento: {filme["Data de lançamento"]}
Data de cadastro: {filme["Data de cadastro"]}
_______________________________\033[0m''')

# exibe um menu e pede para o usuario digitar uma opção que levara a exibição da lista de filmes ou da lista de filmes marcados como favoritos 
def menu_filmes(lista_filmes, lista_favoritos):
    while True:
        print('''
===============================
        Menu filmes
===============================
1. Exibir filmes cadastrados
2. Exibir favoritos
3. Sair
    ''')
        
        opcao = input("Digite uma das opções: ")

        if opcao == '1':
            listar_filmes(lista_filmes)
        elif opcao == '2':
            listar_favoritos(lista_favoritos)
        elif opcao == '3':
            print('Saindo...')
            break
        else:
            print("Opção inválida!")
            
