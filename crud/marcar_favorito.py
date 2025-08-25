from crud.busca_filme import busca_filme
from utils.string_utils import verifica_campo


# Recebe a lista de filmes e a lista de favoritos como parametro
def marcar_desmarcar_favorito(lista_filmes, lista_favoritos):
    while True:
        # Utiliza a função de verificação para validar o campo 
        # Se estiver vazio retorna um erro
        try:
            titulo = verifica_campo(input("Digite o titulo do filme: "))
        except ValueError as e:
            raise(f"\033[93m{e}\033[0m")
        
        # utiliza a função de busca com titulo e a lista de filmes como parametro 
        filme = busca_filme(titulo, lista_filmes)
        
        # se a função de busca não retorna filme algum quebra o looping
        if filme is None:
            break

        # verifica se o filme esta na lista de favoritos
        # se estiver remove ele 
        # caso nao esteja adiciona o filme a lista de favritos 
        if filme in lista_favoritos:
            lista_favoritos.remove(filme)
            print(f"\033[92m{filme['Titulo']} foi removido da lista de favoritos\033[0m")
            break
        else:
            lista_favoritos.append(filme)
            print(f"\033[92m{filme['Titulo']} foi adicionado a lista de favoritos\033[0m")
            break
