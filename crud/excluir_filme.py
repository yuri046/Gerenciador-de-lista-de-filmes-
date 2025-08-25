from crud.busca_filme import busca_filme
from utils.string_utils import verifica_campo


# Recebe como parametro a lista de filmes e lista de filmes marcados como favoritos
# 
def excluir_filme(lista_filmes, lista_favoritos):
    while True:
        # Verifica se o campo esta vazio 
        # Se estiver retorna um erro       
        try:
            titulo = verifica_campo(input("Digite o titulo do filme: "))
        except ValueError as e:
            raise(f"\033[93m{e}\033[0m")
        
        # Utiliza a função de busca para encontrar o filme na lista 
        filme = busca_filme(titulo, lista_filmes)

        # Remove o filme 
        lista_filmes.remove(filme)

        # Se o filme tambem estiver na lista de favoritos remove ele 
        if filme in lista_favoritos:
            lista_favoritos.remove(filme)

        # Exibe uma mensagem de sucesso após excluir o filme e quebra o loopíng
        print("\033[92mFilme excluido com sucesso\033[0m")
        break