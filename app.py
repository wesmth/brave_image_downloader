import os, requests
from dotenv import load_dotenv

os.system('cls' if os.name == 'nt' else 'clear') # limpa o console
load_dotenv()

API_KEY = os.getenv('KEY') # pega a chave API do arquivo .env

if not API_KEY:
    raise ValueError('API KEY não carregou')

print('API Key carregada com sucesso!')


url = "https://api.search.brave.com/res/v1/images/search"

assunto = input('O que você quer ver?\n')
while True:
    quantidade = input('Quantas imagens você quer baixar?\n')

    try:
        quantidade = int(quantidade)
        break
    except ValueError:
        print('Você precisa digitar um número!')


pasta = assunto.strip().replace(' ','_') # recebe o assunto e remove espaços.

if not os.path.exists(pasta):
    os.makedirs(pasta) # checa se a pasta já existe, se não existir, cria a pasta.

print(f'Pasta {pasta} criada!')


params={
    "q":assunto,
    'count':quantidade,
    "safesearch":"off",
} # parametros da pesquisa, assunto, quantidade e filtros

headers = {
    "Accept":"application/json",
    'X-Subscription-Token':API_KEY,
}

response = requests.get(url,headers=headers,params=params) # requisição já com os parâmetros
data = response.json() # resposta da requisição


nome_pasta = assunto.strip().replace(' ','_') # remove espaços do nome

if not os.path.exists(nome_pasta):
    os.makedirs(nome_pasta)


for i, img in enumerate(data['results'],start=1):
    img_url = img['properties']['url']
    print(f'Baixando imagem {i}: {img_url}')

    try:
        img_response = requests.get(img_url,timeout=10)

        caminho_arquivo = os.path.join(nome_pasta,f'imagem_{i}.jpg')

        with open(caminho_arquivo, 'wb') as file:
            file.write(img_response.content)
    except Exception as erro:
        print(f'Erro ao baixar imagem{i}: {erro}.')