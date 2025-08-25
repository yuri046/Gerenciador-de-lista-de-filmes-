from datetime import date

from utils.string_utils import *


# Recebe como parametro a lista de filmes 
# Recebe um dict por meio do formulario e adiciona a lista de filmes
def cadastrar_filme(lista_filmes):
    filme = formulario_filme(lista_filmes)

    # Percorre os filmes na lista verificando o "Titulo"
    # Se o filme estiver cadastrado na lista retorna um erro    
    for filme_cadastrado in lista_filmes:
        if filme["Titulo"] == filme_cadastrado["Titulo"]:
            raise ValueError("O filme já está cadastrado no sistema")
    
    lista_filmes.append(filme)
    print("\033[92mFilme cadastrado com sucesso\033[0m")


# Formulario que recebe os dados do filme
# Retorna um dict de filme 
def formulario_filme(lista_filmes):
    # Verifica o tamanho da lista de filmes e adiciona +1 para criar o ID
    id = len(lista_filmes) + 1

    # Looping para o usuario inserir o titulo
    # Se falhar na verificação lança um erro e pede o titulo novamento
    # Caso não falhe na verificação quebra o looping
    while(True): 
        try: 
            titulo = verifica_campo(input("\nDigite o titulo do filme: ")) 
            break 
        except ValueError as e: 
            print(f'\033[93m{e}\033[0m')

    # A sinopse é opcional então pode ficar em branco
    sinopse = input("\nDigite a sinopse do filme (opcional): ")

    # Looping para verificar o formato da duração do filme
    # Caso seja um inteiro quebra o looping
    # Se não for um inteiro retorna um erro e continua o loopig até o usuario inserir um valor valido 
    while(True):
        try:
            duracao = int(input("\nDigite a duração do filme em minutos (ex: 120): "))
            break
        except ValueError:
            print(ValueError("\033[93mA duração do filme deve estar em minutos (ex: 120)\033[0m "))

    #Verifica o formato da data
    # Se não estiver em formato correto lança um erro e repete o looping até ser inserido o formato correto
    while(True):
        try:
            data_lancamento = formata_data(input("\nDigite a data de lançamento no formato YYYY-MM-DD (2023-01-24): "))
            break
        except ValueError as e:
            print(f'\033[93m{e}\033[0m')

    # Pega a data atual para mostrar quando o filme foi cadastrado no sistema 
    try:
        data_cadastro = date.today()
    except Exception as e:
        raise(f'\033[91m{e}\033[0m')

    return {
        "id": id,
        "Titulo": titulo.strip().title(),
        "Sinopse": sinopse,
        "Duração": duracao,
        "Data de lançamento": data_lancamento,
        "Data de cadastro": data_cadastro,
    }



    
