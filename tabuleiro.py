import random

class Tabuleiro:
    def __init__(self):
        self.tabuleiro = [
            [1,2,3,4,5,6,7,8,9],
            [4,5,6,7,8,9,1,2,3],
            [7,8,9,1,2,3,4,5,6],
            [2,3,4,5,6,7,8,9,1],
            [5,6,7,8,9,1,2,3,4],
            [8,9,1,2,3,4,5,6,7],
            [3,4,5,6,7,8,9,1,2],
            [6,7,8,9,1,2,3,4,5],
            [9,1,2,3,4,5,6,7,8]
        ]

    def mostrar(self):
        for i, linha in enumerate(self.tabuleiro):
            if i % 3 == 0 and i != 0:
                print("------+------+------")
            for j, numero in enumerate(linha):
                if j % 3 == 0 and j != 0:
                    print("|", end=" ")
                print(numero if numero != 0 else ".", end=" ")
            print()

    def checa_vitoria(self):
        return all(0 not in linha for linha in self.tabuleiro)

    def checa_linha(self, numero, linha):
        return numero in self.tabuleiro[linha]

    def checa_colunas(self, numero, coluna):
        for linha in self.tabuleiro:
            if linha[coluna] == numero:
                return True
        return False

    def checa_quadrante(self, numero, linha, coluna):
        linha_inicio = (linha // 3) * 3
        coluna_inicio = (coluna // 3) * 3
        for l in range(linha_inicio, linha_inicio + 3):
            for c in range(coluna_inicio, coluna_inicio + 3):
                if self.tabuleiro[l][c] == numero:
                    return True
        return False

    def trocar_linhas_bloco(self, bloco):
        linha1 = bloco * 3 + random.randint(0, 2)
        linha2 = bloco * 3 + random.randint(0, 2)
        self.tabuleiro[linha1], self.tabuleiro[linha2] = self.tabuleiro[linha2], self.tabuleiro[linha1]

    def trocar_colunas_bloco(self, bloco):
        col1 = bloco * 3 + random.randint(0, 2)
        col2 = bloco * 3 + random.randint(0, 2)
        for i in range(9):
            self.tabuleiro[i][col1], self.tabuleiro[i][col2] = self.tabuleiro[i][col2], self.tabuleiro[i][col1]

    def trocar_blocos_linhas(self):
        bloco1 = random.randint(0, 2) * 3
        bloco2 = random.randint(0, 2) * 3
        for i in range(3):
            self.tabuleiro[bloco1+i], self.tabuleiro[bloco2+i] = self.tabuleiro[bloco2+i], self.tabuleiro[bloco1+i]

    def trocar_blocos_colunas(self):
        bloco1 = random.randint(0, 2) * 3
        bloco2 = random.randint(0, 2) * 3
        for linha in self.tabuleiro:
            for i in range(3):
                linha[bloco1+i], linha[bloco2+i] = linha[bloco2+i], linha[bloco1+i]

    def aleatorizar_numeros(self):
        for _ in range(10):
            self.trocar_linhas_bloco(random.randint(0, 2))
            self.trocar_colunas_bloco(random.randint(0, 2))
            self.trocar_blocos_linhas()
            self.trocar_blocos_colunas()

        removidos = 40
        while removidos > 0:
            linha = random.randint(0, 8)
            coluna = random.randint(0, 8)
            if self.tabuleiro[linha][coluna] != 0:
                self.tabuleiro[linha][coluna] = 0
                removidos -= 1
