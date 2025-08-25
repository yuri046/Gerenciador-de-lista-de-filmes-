from datetime import date

#
# Verifica se o campo está vazio 
# Caso esteja lança um erro 
# Se não estiver vazio retorna o campo inserido

def verifica_campo(campo):
    if(campo.strip() == ''):
        raise ValueError(f"O campo não pode estar em branco!")
    return campo

# Converte uma string data para um objeto date 
# se a data não estiver no formato correto retorna um erro 
def formata_data(str_data):
    try:
        return date.fromisoformat(str_data)
    except ValueError:
        raise ValueError("A data precisa estar no formato correto YYYY-MM-DD")