import pyautogui
import time
#como eu faria para resolver manualmente ?
# Passo 1 = entrar no sistema da empresa 
#abrir o navegador 
pyautogui.PAUSE = 1 # esperar 1 segundo para cada ação
link = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login'
pyautogui.press('win')
pyautogui.write('egde')
pyautogui.press('enter')
pyautogui.write(link)

# Passo 2 = Fazer login
# CLICAR PARA COLOCAR O CODIGO

pyautogui.press('enter')
time.sleep(3) # pede para esperar 3 segundos 
pyautogui.click(x=436, y=399)
pyautogui.write('eemanuel643789@gmail.com')
pyautogui.press('tab')
pyautogui.write('SENHA')
pyautogui.press('tab')# passar para o botão login
pyautogui.press('enter')
time.sleep(4) # fazer tempo maior para o site carregar

# Passo 3 = Abrir base de dados 
import pandas
tabela = pandas.read_csv('produtos.csv')# coloca o formato do arquivo
print(tabela)

for linha in tabela.index:

# Passo 4 = Cadastrar o produto 
    pyautogui.click(x=426, y=288)
    codigo = tabela.loc[linha, 'codigo']# loc serve para localizar o produto 
    pyautogui.write(codigo)
    pyautogui.press('tab')
    marca = tabela.loc[linha,'marca']
    pyautogui.write(marca)
    pyautogui.press('tab')
    tipo = tabela.loc[linha,'tipo']
    pyautogui.write(tipo)
    pyautogui.press('tab')
    categoria = str(tabela.loc[linha,'tipo'])
    pyautogui.write(categoria)
    pyautogui.press('tab')
    preco = str(tabela.loc[linha,'preço_unitario'])
    pyautogui.write(preco)
    pyautogui.press('tab')
    custo = str(tabela.loc[linha,'custo'])
    pyautogui.write(custo)
    pyautogui.press('tab')
    obs = tabela.loc[linha,'obs']
    pyautogui.write(obs)
    pyautogui.press('tab')
    pyautogui.press('enter')

    
# Passo 5 = repetir todos os passos
    pyautogui.scroll(5000)
#pyautogui - pacorte de codigo
#import pyautogui -> usado paar automazar o hardware 


'''pyautogui.click -> clica
pyautogui.write -> escreve um texto
pyautogui.press -> aperta uma tecla
pyautogui.hotkey -> aperta um atalho'''

