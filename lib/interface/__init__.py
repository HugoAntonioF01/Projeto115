def leia_int(msg):
    while True:
        try:
            n = int(input(msg))
        except (TypeError, ValueError):
            print('Erro, digite um valor invalido!')
        except (KeyboardInterrupt):
            print('Entrada interrompida pelo usuário!')
            return 0
        else:
            return n

def linha(tam = 42):
    return '-' * tam

def cabecalho(txt):
    print(linha())
    print(txt.center(42))
    print(linha())

def menu(lista):
    cabecalho('MENU PRINCIPAL')
    c = 1
    for item in lista:
        print(f'{c} - {item}')
        c = c + 1
    print(linha())
    opc = leia_int('Sua Opcão: ')
    return opc

