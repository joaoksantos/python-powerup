import pyautogui as pyg
import pandas as pd

pyg.PAUSE = 3
link = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login'
email = 'pythonimpresisonador@gmail.com'

# Passo 1 - Entrar no sistema da empresa
pyg.press('win')
pyg.write('Google Chrome')
pyg.press('enter')

pyg.write(link)
pyg.press('enter')

pyg.sleep(3)

# Passo 2 - Fazer login
pyg.click(x=553,y=413)
pyg.write(email)
pyg.press('tab')
pyg.write('123456')
pyg.press('tab')
pyg.press('enter')

pyg.sleep(3)
# Passo 3 - Acessas a base de dados
tabela = pd.read_csv('produtos.csv')

# Passo 4 - Fazer Cadastro o produto

for linhas in tabela.index:
    pyg.click(x=515, y=282)
    # codigo
    pyg.write(str(tabela.loc[0,'codigo']))
    pyg.press('tab')
    # marca
    pyg.write(str(tabela.loc[linhas,'marca']))
    pyg.press('tab')
    # tipo
    pyg.write(str(tabela.loc[linhas,'tipo']))
    pyg.press('tab')
    # categoria
    pyg.write(str(tabela.loc[linhas,'categoria']))      
    pyg.press('tab')
    # preco
    pyg.write(str(tabela.loc[linhas,'preco_unitario']))      
    pyg.press('tab')
    # custo
    pyg.write(str(tabela.loc[linhas,'custo']))      
    pyg.press('tab')
    # observacao
    obs = str(tabela.loc[linhas,'obs'])
    if obs != 'nan':
        pyg.write(obs)      
    pyg.press('tab')

    pyg.press('enter')

    pyg.scroll(1000)

# Passo 5 - Repetir o passo 4 para cada produto
