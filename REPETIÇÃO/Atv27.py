print('=---= LIMITE DA CARGA  TOTAL - 500KG =---=')
print('--='* 10)

Peso_total = 0
caixas = 0

while True:
    carga = float(input('Qual o peso da carga?: '))
    if carga <= 500:
        if Peso_total <= 500:
            Peso_total = Peso_total + carga
            caixas += 1
        else:
            print('CARGA EXEDIDA, CAIXA N EMBARCADA!!')
            break
    else:
        print('CARGA EXEDIDA, CAIXA N EMBARCADA!!')
        break

print(f'O peso total foi de {Peso_total:.2f}KG')
print(f'E foram embarcadas {caixas} caixas!')


'''2. Simulador de Descarga de Bateria
Contexto: Um smartphone começa com 100% de 
bateria. A cada ciclo (hora), o usuário escolhe 
o que está fazendo no aparelho: 1 - Redes Sociais
(-8%), 2 - Jogo Pesado (-22%), 3 - Modo Economia
(-3%), ou 4 - Carregar rápido (+15%, travado no 
teto de 100%).
Desafio: O laço roda enquanto a bateria for 
maior que 0%. 
A cada rodada, exibe a porcentagem atual e 
pergunta a atividade. Quando chegar a 0% ou 
menos, o programa encerra com "Celular 
desligado" e informa quantas "horas" o aparelho 
durou.'''

bateria = 100

print('OQUE DESEJA FAZER NO CELULAR')
print('--='*10)
print('1- REDES SOCIAIS')
print('2 - JOGO PESADO')
print('3- MODO ECONOMIA')
print('4 - CARREGAMENTO RAPIDO')

bateria = 100
print(f'O percentual da bateria é de {bateria}%')
while True:
    escolha= input('Digite a atividade escolhida:')

    if escolha == '1':
        bateria = bateria - 8
        print('Você ultilizou ''8%' ' da bateria')
    if escolha == '2':
        bateria = bateria - 15
        print('Você ultilizou ''15%' ' da bateria')

    if escolha == '3':
        bateria = bateria - 3
        print('Você ultilizou ''3%' ' da bateria')

    if escolha == '4':
        bateria  += 15
        print('Você recarregou ''15%' 'da bateria')

    if bateria <= 0:
        bateria = 0
        break

    if  bateria > 100:
        bateria = 100

    print(f'O percentual da bateria é de {bateria}%')
   
print('A bateria chegou a 0 %')
