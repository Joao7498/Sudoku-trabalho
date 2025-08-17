import random, os

tabela = [
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
]

def mostrar(numeros):
    for i, linha in enumerate(numeros):
        if i % 3 == 0 and i != 0:
            print("------+------+------")
        for j, numero in enumerate(linha):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(numero if numero != 0 else ".", end=" ")
        print()

def checa_linha(tabela, numero, linha):
    return numero in tabela[linha]

def checa_colunas(tabela, coluna, numero):
    for linha in tabela:
        if linha[coluna] == numero:
            return True
    return False

def checa_quadrante(tabela, numero, linha, coluna):
    linha_inicio = (linha // 3) * 3
    coluna_inicio = (coluna // 3) * 3
    for l in range(linha_inicio, linha_inicio + 3):
        for c in range(coluna_inicio, coluna_inicio + 3):
            if tabela[l][c] == numero:
                return True
    return False

def checa_vitoria(tabela):
    return all(0 not in linha for linha in tabela)

qt_nums = 40
while qt_nums > 0:
    linha = random.randint(0, 8)
    coluna = random.randint(0, 8)
    numero_aleatorio = random.randint(1, 9)
    if (not checa_quadrante(tabela, numero_aleatorio, linha, coluna) and 
        not checa_linha(tabela, numero_aleatorio, linha) and 
        not checa_colunas(tabela, coluna, numero_aleatorio)):
        tabela[linha][coluna] = numero_aleatorio
        qt_nums -= 1

print("Bem vindo ao Jogo Sudoku ")
while True:
    print("1 Jogar           2 Regras            3 Sair")
    opcao = input("O que deseja fazer? ")

    if opcao == "1":
        os.system("cls")
        while True:
            mostrar(tabela)
            linha = int(input("Insira o número da linha que se deseja alterar: ")) - 1
            coluna = int(input("Insira o número da coluna que se deseja alterar: ")) - 1

            if 0 <= coluna <= 8 and 0 <= linha <= 8:
                numero = int(input("Insira o número que se deseja ser insirido: "))
                while True:
                    if checa_linha(tabela, numero, linha):
                        os.system("cls")
                        print("Esse número já está na linha designada.")
                        break
                    elif checa_colunas(tabela, coluna, numero):
                        os.system("cls")
                        print("Esse número já está na coluna designada.")
                        break
                    elif checa_quadrante(tabela, numero, linha, coluna):
                        os.system("cls")
                        print("Esse número já está no quadrante designado.")
                        break
                    elif 1 <= numero <= 9:
                        os.system("cls")
                        tabela[linha][coluna] = numero
                        break
                    else:
                        os.system("cls")
                        print("Erro! Insira um número valido.")
                        break
            elif checa_vitoria(tabela):
                mostrar(tabela)
                print("Parábens! Você completou o JOgo sudoku ")
                break
            else:
                os.system("cls")
                print("Erro! Por favor insira um número valido.")

    elif opcao == "2":
        os.system("cls")
        print("O Sudoku é um jogo de lógica numérica.Ele é jogado em uma grade 9x9, que está dividida em 9 quadrantes menores (3x3). ")
        print("Números: Use apenas os números de 1 a 9. ")
        print("Linhas: Cada linha horizontal deve conter os números de 1 a 9, sem repetições. ")
        print("Colunas: Cada coluna vertical deve conter os números de 1 a 9, sem repetições. ")
        print("Blocos: Cada um dos nove blocos 3x3 deve conter os números de 1 a 9, sem repetições. ")
        print("Você vence quando:Todas as linhas têm os números de 1 a 9, sem repetir.Todas as colunas têm os números de 1 a 9, sem repetir. Todos os blocos 3x3 têm os números de 1 a 9, sem repetir. ")

    elif opcao == "3":
        break
    else:
        os.system("cls")
        print("Por favor insira um número valido.")
