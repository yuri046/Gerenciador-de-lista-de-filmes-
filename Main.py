from crud.busca_filme import busca_filme
from crud.cadastro import cadastrar_filme
from crud.excluir_filme import excluir_filme
from crud.listar_filmes import menu_filmes
from crud.marcar_favorito import marcar_desmarcar_favorito

# exibe o menu principal 

def exibir_menu():
    # cria 2 listas vazias para salvar os filmes cadastrados e para os filmes marcados como favorito 
    lista_filmes = []
    filmes_favoritos = []

    # Looping para exibir o menu 
    while(True):
        print('''
=============================
       Menu principal        |
=============================

1. Cadastrar filme
2. Listar filmes
3. Marcar/Remover como favorito
4. Remover filme
5. Encerrar programa
''')
        # pede que o usuario digite uma das opçoes do menu 
        opcao = input("Digite a opçao desejada (1-5): ")

        if(opcao == '1'):
            try:
                cadastrar_filme(lista_filmes)
            except Exception as e:
                print(f"\033[91mErro ao cadastrar filme: \n     {e}\033[0m")
        elif(opcao == '2'):
            menu_filmes(lista_filmes, filmes_favoritos)
        elif(opcao == '3'):
            marcar_desmarcar_favorito(lista_filmes, filmes_favoritos)
        elif(opcao == '4'):
            excluir_filme(lista_filmes, filmes_favoritos)
        elif(opcao == '5'):
            print('Encerrando programa...')
            break
        else:
            print('\033[93mOpção inválida\033[0m')


exibir_menu()