import os
from selenium import webdriver 
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


os.system('cls' if os.name =='nt'else 'clear') # limpa o console para que fique menos poluido


"""
1- Digitar o assunto - OK
2- Digitar a quantidade de imagens - OK
3- Abrir Chrome - OK
4- Ir para https://images.google.com/?hl=pt-br - OK
5- Digitar assunto na barra de pesquisa - OK
6- Se existir filtro, remover - OK
7- Baixar o número de imagens solicitadas

"""

# as linhas abaixo receberão o assunto e quantidade de imagens.
assunto = input('Digite o assunto da pesquisa: ')
while True:
    quantidade = input('Digite a quantidade de imagens que você quer baixar:')
    
    if quantidade.isdigit():
        quantidade = int(quantidade)
        break
    else:
        print('Você precisa digitar um número.')


service = Service(ChromeDriverManager().install())
chrome = webdriver.Chrome(service=service) 
chrome.maximize_window()
chrome.get('https://images.google.com/?hl=pt-br')
# Estas 3 linhas acima irão abrir o chrome já na página de pesquisa de imagens do Google.


wait = WebDriverWait(chrome,10) # espera o elemento surgir
campo_pesquisa = wait.until(EC.presence_of_element_located((By.NAME,'q'))) # Aguarda a barra de pesquisa aparecer na tela e então a encontra.
campo_pesquisa.send_keys(assunto) # digita o assunto na barra de pesquisa.
campo_pesquisa.send_keys(Keys.ENTER)
# Essas linhas acima irão digitar o assunto que o usuário escreveu e irão pesquisar 



def filtro():# Essa função verifica se o filtro de segunraça 
    filtro = None
    try:
        filtro = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="oFNiHe"]/div/div/div[1]/div/div/div[2]/div[2]/div')))
        print('Filtro de pesquisa encontrado')
    except:
        print('Não foi encontrado filtro de pesquisa.\nPesquisa segura.')

    if filtro:
        filtro.click()
        print('Filtro de pesquisa desativado.')

filtro()# comente esta linha para não usar essa função.

miniaturas = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME,'YQ4gaf')))#Encontra as imagens a partira das miniaturas e devolve uma lista de miniaturas.  



sair = input('Aperte enter para encerrar.')