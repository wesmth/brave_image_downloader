<<<<<<< HEAD
# 📸 Google Images Downloader (Selenium)

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Selenium](https://img.shields.io/badge/Selenium-Automation-green)
![Status](https://img.shields.io/badge/Status-Em%20desenvolvimento-yellow)

Projeto de estudo desenvolvido em **Python com Selenium**, com o objetivo de praticar automação web por meio de um fluxo real: **pesquisa e download de imagens do Google Imagens**.

> ⚠️ Este projeto tem fins **exclusivamente educacionais**.

---

## 📖 Sobre o Projeto

Este script automatiza a navegação no **Google Imagens**, permitindo que o usuário informe:
- o **assunto da pesquisa**
- a **quantidade de imagens** desejada

A partir disso, o script executa todas as etapas necessárias no navegador de forma automática.

O foco principal do projeto é **aprender Selenium na prática**, lidando com problemas reais como:
- DOM dinâmico
- esperas de carregamento
- tratamento de exceções
- validação de entrada do usuário

---

## 🎯 Objetivos de Aprendizado

Durante o desenvolvimento deste projeto, são praticados os seguintes conceitos:

- Automação de navegador com Selenium
- Localização de elementos (`By.NAME`, `By.XPATH`, etc.)
- Uso de **esperas explícitas** (`WebDriverWait`, `ExpectedConditions`)
- Tratamento de exceções (`try/except`)
- Validação de input do usuário
- Organização do código em funções
- Controle de fluxo baseado na estrutura da página
- Gerenciamento automático do ChromeDriver com `webdriver-manager`

---

## ⚙️ Funcionamento

O script segue o fluxo abaixo:

1. Solicita ao usuário:
   - o assunto da pesquisa
   - a quantidade de imagens (somente números são aceitos)
2. Abre automaticamente o navegador Google Chrome
3. Acessa o site **Google Imagens**
4. Insere o termo pesquisado na barra de busca
5. Verifica se o filtro de segurança (SafeSearch) está ativo:
   - Caso exista, o script tenta desativá-lo
   - Parte-se do princípio de que o usuário tem ciência do conteúdo pesquisado
6. 🚧 Inicia (em desenvolvimento) o processo de coleta e download das imagens solicitadas

---

## ⚠️ Avisos Importantes

- O Google Imagens possui um **DOM altamente dinâmico**, o que pode tornar seletores instáveis.
- Em alguns pontos, foi utilizado **XPath absoluto** de forma consciente, apenas para fins de estudo.
- Alterações no site do Google podem quebrar o script — isso é esperado.
- O projeto **não segue padrões corporativos rígidos**, pois o objetivo é aprendizado, não produção.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Selenium**
- **WebDriver Manager**
- **Google Chrome**

---

## 🚧 Status do Projeto

🔨 **Em desenvolvimento (projeto de estudo)**

### Próximas etapas planejadas:
- Implementação do download das imagens
- Rolagem automática da página
- Coleta dinâmica de múltiplos elementos (`find_elements`)
- Organização dos arquivos baixados por pasta/assunto

---

## 📌 Considerações Finais

Este projeto representa um **objeto inicial de estudo em Selenium**, focado na compreensão prática da automação web em um cenário real.

Problemas conhecidos, limitações e decisões não ideais fazem parte do processo e são **assumidas conscientemente**, pois o objetivo principal é a evolução gradual no aprendizado.

---
=======
# google_image_downloader
Um script em Selenium e Python para automatizar a busca e download de imagens do Google Images - Objeto de Estudo.
>>>>>>> 77577680cb1ca74cdcd8fd30519656229e9a058b
