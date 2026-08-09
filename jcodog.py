import requests

# Função para consultar dados de uma pessoa por nome
def consultar_dados_por_nome(nome):
    url = f'https://api.pessoasreais.com.br/nome/{nome}'
    response = requests.get(url)
    if response.status_code == 200:
        dados = response.json()
        return dados
    else:
        print(f"Erro ao consultar dados: {response.status_code}")
        return None

# Função para consultar dados de uma pessoa por CPF
def consultar_dados_por_cpf(cpf):
    url = f'https://api.pessoasreais.com.br/cpf/{cpf}'
    response = requests.get(url)
    if response.status_code == 200:
        dados = response.json()
        return dados
    else:
        print(f"Erro ao consultar dados: {response.status_code}")
        return None

# Função para consultar dados de uma pessoa por telefone
def consultar_dados_por_telefone(telefone):
    url = f'https://api.pessoasreais.com.br/telefone/{telefone}'
    response = requests.get(url)
    if response.status_code == 200:
        dados = response.json()
        return dados
    else:
        print(f"Erro ao consultar dados: {response.status_code}")
        return None

# Exemplo de uso
nome = input("Digite o nome da pessoa: ")
dados_nome = consultar_dados_por_nome(nome)
if dados_nome:
    print("Dados encontrados por nome:")
    print(dados_nome)

cpf = input("Digite o CPF da pessoa: ")
dados_cpf = consultar_dados_por_cpf(cpf)
if dados_cpf:
    print("Dados encontrados por CPF:")
    print(dados_cpf)

telefone = input("Digite o telefone da pessoa: ")
dados_telefone = consultar_dados_por_telefone(telefone)
if dados_telefone:
    print("Dados encontrados por telefone:")
    print(dados_telefone)