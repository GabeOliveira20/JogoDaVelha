tabuleiro = [           
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    ]

Jogador = 'X'

def exibeTabuleiro():
    for linha in tabuleiro:
        print('|'.join(linha))
        print('-' * 5)

def jogada(linha, coluna):
    if (
        not 0 <= linha <= 2 or 
        not 0 <= coluna <= 2 or 
        tabuleiro[linha][coluna] != ' '
    ):
        print('Jogada inválida!')
    if tabuleiro[linha][coluna] != ' ':
        print('Jogada inválida!')
        return Jogador
    tabuleiro[linha][coluna] = Jogador
    return 'O' if Jogador == 'X' else 'X'

def temGanhador():
    """Verifica as linhas"""
    for linha in range(3):
     if(
        tabuleiro[linha][0] != ' 'and
        tabuleiro[linha][0] == tabuleiro[linha][1] and
        tabuleiro[linha][0] == tabuleiro[linha][2]
    ):
        print(f'{tabuleiro[0][0]} GANHOU!!')
        return True
    
    """Verificar as colunas"""
    for linha in range(3):
        if(
            tabuleiro[coluna][0] != ' 'and
            tabuleiro[coluna][0] == tabuleiro[coluna][1] and
            tabuleiro[coluna][0] == tabuleiro[coluna][2]
        ):
            print(f'{tabuleiro[0][0]} GANHOU!!')
            return True
        
    
    """ Verifica as diagonais """
    if (
        tabuleiro[1][1] != ' ' and
        (
            (
                tabuleiro[0][0] == tabuleiro[1][1] and
                tabuleiro[0][0] == tabuleiro[2][2]
            ) or
            (
                tabuleiro[0][2] == tabuleiro[1][1] and
                tabuleiro[1][1] == tabuleiro[2][0]
            )
        )
    ):
            print(f'{tabuleiro[1][1]} GANHOU!!!')
            return True
    
def temEmpate():
    for linha in range(3):
        for coluna in range(3):
            if tabuleiro[linha][coluna] == ' ':
                return False
    print('Acabou empatado!')
    return True

while True:
    print(f'Jogador da vez: {Jogador}')
    try:
        linha = int(input('Digite a Linha: '))
        coluna = int(input('Digite a coluna: '))
        Jogador = jogada(linha, coluna)

    except (IndexError):
        print('Digite Valores numéricos entre 0 e 2')
    
    except (ValueError):
        print('Os valores devem ser números inteiros')

    exibeTabuleiro()
    if temGanhador() or temEmpate():
        break    

    

    