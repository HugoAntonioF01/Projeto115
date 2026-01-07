from lib.interface import *

from lib.arquivo import *
from time import  sleep
#cabecalho('Testando 123')

arq = 'cursoemvideo.txt'

if not arquivoExiste(arq):
    criarArquivo(arq)

while True:
    resposta = menu(['Ver pessoas cadastradas', 'Cadastrar novas pessoas pessoas', 'Sair do sistema'])
    if resposta == 1:

        # cabecalho('Opcão 1')
        lerArquivo(arq)
    elif resposta == 2:
        cabecalho('Opção 2')
    elif resposta == 3:
        cabecalho('Saindo do sistema... Até logo!')
        break
    else:
        print('Erro! Digite uma opção valida!')
    sleep(2)

