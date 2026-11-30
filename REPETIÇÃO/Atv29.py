
Peça_rejeitada = 0
Quantidade_peças = 0

while True:
    print('=---'*10)
    print('Digite o tamanho da peça, ou digite 0 para encerrar ')
    print('=---'*10)

    Peça = float(input('Qual o tamanho da peça?:'))
    Tolerancia = abs( Peça - 10)
    
    if Tolerancia >= 0.2 and Peça > 0:
        print('PEÇA REJEITADA!!!')
        Peça_rejeitada += 1
        if Peça_rejeitada == 3:
            print('PARADA DE EMEGENCIA!!!')
            print(f'Foram feitas {Quantidade_peças} peças')
            break
    elif Tolerancia < 0.2:
        Quantidade_peças += 1
        Peça_rejeitada = 0
        
    if Peça == 0:
        print('PARA MANUAL')
        print(f'Foram feitas {Quantidade_peças} peças')
        break

