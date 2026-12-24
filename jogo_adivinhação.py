# Crie um programa que sorteia um número inteiro entre 1 e 10 usando a biblioteca random.
# O jogador tem que tentar adivinhar esse número.
# O jogo deve continuar perguntando até o jogador acertar.
# A cada tentativa, o programa deve informar:
# "Muito alto!" se o palpite for maior que o número sorteado
# "Muito baixo!" se for menor
# "Acertou!" se for igual
# Ao final, informe quantas tentativas foram necessárias para acertar.

from random import randint


def pedir_palpite():
    while True:
        try:
            palpite = int(input('Digite um número entre 1 e 10: '))
        except ValueError:
            print('Entrada inválida! Digite apenas números inteiros.')
            continue
        if palpite < 1 or palpite > 10:
            print('Número fora do intervalo!')
            continue
        return palpite


def jogar_partida():
    aleatorio = randint(1, 10)
    tentativas = 0
    
    while True:
        palpite = pedir_palpite()
        tentativas += 1
        if palpite < aleatorio:
            print('Muito baixo!')
        elif palpite > aleatorio:
            print('Muito alto!')
        else:
            print('Acertou')
            break

    print(f'Total de tentativas: {tentativas}')


def main():
    print('=== JOGO DA ADIVINHAÇÃO ===')

    while input('Digite "sim" para começar a jogar: ').strip().lower() != 'sim':
        print('Você precisa digitar "sim" para continuar.')

    print('Jogo iniciado. Tente adivinhar o número!')

    while True:
        jogar_partida()
        if input('Deseja jogar novamente? (sim/não): ').strip().lower() != 'sim':
            break

    print('Obrigado por jogar o JOGO DA ADIVINHAÇÃO. Até mais!')


main()