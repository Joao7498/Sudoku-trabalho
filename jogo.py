import os
from tabuleiro import Tabuleiro

class JogoBase:
    def __init__(self):
        self.nome = "Sudoku"

class Jogo(JogoBase):
    def __init__(self):
        super().__init__()
        self.tabuleiro = Tabuleiro()
        self.tabuleiro.aleatorizar_numeros()

    def iniciar(self):
        self.menu()

    def menu(self):
        print(f"Bem-vindo ao {self.nome}")
        while True:
            print("1 Jogar    2 Regras    3 Sair")
            opcao = input("Escolha: ")

            if opcao == "1":
                os.system("cls" if os.name == "nt" else "clear")
                self.jogar()

            elif opcao == "2":
                os.system("cls" if os.name == "nt" else "clear")
                print("Regras do Sudoku:")
                print("Complete a grade 9x9 sem repetir números em linha, coluna e quadrante.\n")

            elif opcao == "3":
                print("Saindo")
                break

            else:
                print("Opção inválida!")

    def jogar(self):
        while True:
            self.tabuleiro.mostrar()

            try:
                linha = int(input("Linha (1-9): ")) - 1
                coluna = int(input("Coluna (1-9): ")) - 1
            except:
                os.system("cls" if os.name == "nt" else "clear")
                print("Digite apenas números!")
                continue

            if not (0 <= linha <= 8 and 0 <= coluna <= 8):
                os.system("cls" if os.name == "nt" else "clear")
                print("Posição inválida!")
                continue

            try:
                numero = int(input("Número (1-9): "))
            except:
                os.system("cls" if os.name == "nt" else "clear")
                print("Digite apenas números!")
                continue

            if not (1 <= numero <= 9):
                print("Número inválido!")
                continue

            if self.tabuleiro.checa_linha(numero, linha):
                print("Esse número já está na linha!")
                continue

            if self.tabuleiro.checa_colunas(numero, coluna):
                print("Esse número já está na coluna!")
                continue

            if self.tabuleiro.checa_quadrante(numero, linha, coluna):
                print("Esse número já está no quadrante!")
                continue

            self.tabuleiro.tabuleiro[linha][coluna] = numero
            os.system("cls" if os.name == "nt" else "clear")

            if self.tabuleiro.checa_vitoria():
                self.tabuleiro.mostrar()
                print("PARABÉNS! Você completou o Sudoku.")
                break


if __name__ == "__main__":
    jogo = Jogo()
    jogo.iniciar()
