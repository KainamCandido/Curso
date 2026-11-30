'''3. Cabo de Guerra Digital
Contexto: Dois times (Time A e Time B) disputam um cabo de 
guerra. A corda começa na posição 0. Se chegar a -10, o Time 
A vence; se chegar a +10, o Time B vence.Desafio: A cada 
rodada, cada time escolhe uma "força" (um número inteiro de 1 a 5). 
Porém, se os dois escolherem o mesmo número, ninguém se 
move (empate de força). Caso contrário, quem escolheu o número 
maior puxa a corda em 1 unidade para o seu lado. O laço continua 
até que alguém atinja -10 ou +10. (Variação: usar a biblioteca 
random para o computador ser o Time B).
Por que funciona: Introduz condições compostas no 
while (while -10 < corda < 10:) e visualização simples de 
progresso (ex: imprimir uma barra mostrando onde está o 
nó da corda).'''


# Posição_da_corda = 0

# while True:
#     print(f'A posicão da corda é {Posição_da_corda}')
    
#     timeA = int(input('(TIME A) Digite um numero de 1 a 5: '))
#     timeB = int(input('(TIME B) Digite um numero de 1 a 5: '))

#     if  timeA > timeB :
#         Posição_da_corda = Posição_da_corda - 1
    
#     if timeA < timeB:
#         Posição_da_corda += 1
    
#     if timeA == timeB:
#         Posição_da_corda = Posição_da_corda
    
#     if Posição_da_corda == 10 :
#         print(f'A posicão da corda é +{Posição_da_corda}')
#         print('Time B venceu!!!!')
#         break
    
#     if Posição_da_corda == -10:
#         print(f'A posicão da corda é {Posição_da_corda}')
#         print('Time A venceu !!!')
        # break

'''4. O Cofre com Dicas de Proximidade (Quente ou Frio)
Contexto: Uma variação mais inteligente do jogo de adivinhação. 
Existe uma senha secreta de 0 a 100 definida no código (ou gerada 
aleatoriamente).
Desafio: O usuário tenta adivinhar a senha. A cada erro, o 
programa calcula a diferença absoluta (abs(senha - palpite)) e 
dá dicas térmicas:
Diferença <= 5: "Pegando fogo!"
Diferença <= 15: "Quente!"
Diferença <= 30: "Morno..."
Diferença > 30: "Congelando!"
O jogador tem energia limitada (ex: começa com 100 pontos 
e perde 15 a cada erro). O laço para se acertar a 
senha ou se a energia zerar.
Por que funciona: Ensina múltiplas condições de parada 
(vitória vs. derrota) usando operadores lógicos (and).'''

# import random
# senha = random.randint(0, 100) 
# Energia = 20
# while True:

#     tentativa = int(input('Digite o numero da sua tentativa: '))
#     Diferença = abs(senha - tentativa)

#     if  Diferença <= 5 and Diferença > 0: 
#         print('Pegando fogo!')
    
#         print('--='*5)

#     elif  Diferença <= 15 and Diferença > 5: 
#         print('Quente!')
    
#         print('--='*5)

#     elif  Diferença <= 30 and Diferença > 15: 
#         print('Morno')
#         print('--='*5)

#     elif  Diferença > 30: 
#         print('Congelando!')
#         print('--='*5)

#     elif Diferença == 0:
#         print(f'Você acertou a senha era {senha}')
#         break
        
#     Energia = Energia - 1
    
#     if Energia  ==  0:
#         print('Você perdeu!!!')
#         print('Sua energia acabou!!!')
#         break


'''5. Terminal de Caixa Eletrônico com Bloqueio e Menu
Contexto: Um sistema bancário simples que exige autenticação 
antes de liberar as operações.
Desafio:Primeiro while (Autenticação): O usuário tem até 3 
tentativas para acertar o PIN ("1234"). Se errar 3 vezes, 
o programa encerra com "Cartão Bloqueado".
Segundo while (Menu de Operações): Se acertar, entra no sistema 
com saldo inicial de R$ 1.000,00. O menu oferece 1 - Ver Saldo, 
2 - Sacar (não permite sacar mais que o saldo), 3 - Depositar 
e 0 - Sair. O programa só encerra quando o usuário digitar 0.
Por que funciona: Mostra o uso prático mais comum do while no 
mundo real: menus persistentes e bloqueio por tentativas.'''


Tentativas = 0
Saldo = 1000

while Tentativas != 4:
    senha = input('Digite a senha do banco: ')
    if senha == '1234':
        while True:
            print('-=-'*5)
            print('1 - Ver Saldo')
            print('2 - Sacar')
            print('3 - Depositar ')
            print('0 - Sair')
            print('-=-'*5)
            operaçao = int(input('Oque deseja fazer?: '))

            if operaçao == 1:
                print(f'Seu Saldo é de RS${Saldo:.2f}')
            if operaçao == 2:
                sacar= float(input('Quanto deseja sacar?: '))
                if sacar > Saldo:
                    print('Não é permitido sacar mais que o Saldo!')
                else:
                    Saldo = Saldo - sacar

            if operaçao == 3:
                Deposito = float(input('Quanto deseja depositar?: '))
                Saldo = Saldo + Deposito
            if operaçao == 0:
                break
        if operaçao == 0:
            break
    else:
        Tentativas += 1 
if Tentativas == 4:
    print('Cartão Bloqueado')
else:
    print('-=-'*5)
    print('BANCO FECHADO!!!')
    print('AÇÃO COMCLUIDA')
    print('-=-'*5)
