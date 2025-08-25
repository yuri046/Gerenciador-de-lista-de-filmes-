# recebe como parametro o titulo do filme a ser buscado e uma lista de filmes
# Itera pela lista verificando o campo "Titulo" e caso seja igual retorna o filme
# Se não encontrar exibe uma mensagem 

def busca_filme(titulo, lista_filmes):
    for filme in lista_filmes:
        if filme["Titulo"].lower().strip() == titulo.strip().lower():
            return filme

    print("\033[93mFilme não encontrado!\033[0m")

