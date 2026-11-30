'''while True :
    nome = input("Escreva seu nome: ").upper()

    if nome == "JOAQUIM" :
        print(f'Ola{nome}')
        break
    else:
        print ('Usuario errado.')

print('Acesso concedido')
 
palavra = ' '

while palavra != "chega":
    palavra = input('Digite uma palavra:').lower()
    if palavra != 'CHEGA':
        print(f'Você disse{palavra}')
    else:
        break



meta = 0
dias = 0

while meta < 50:
    dinheiro = int(input('Quanto vc quer colocar no cofrinho hj?:'))
    meta = meta + dinheiro
    dias += 1
    if meta >= 50:
        print('Meta atingida!!!!')
        print(f'Valor total foi de  RS${meta:.2f}')
        print(f'Voce levou {dias} dias para conseguir a meta')
        break
    else:
        print(f'Você arrecadou RS${meta:.2f}')
'''

lista = 0
soma = 0
while True:
    item = input('Digite um items da lista de compra:').lower()
    if item != 'fim':
        valor = float(input('Qual o valor do item: '))
        soma = soma + valor
        lista += 1
    else:
        break
print(f'voce adicionu {lista} items , a sua lista de comprar')
print(f'A lista de compras ficou no valor de RS${soma:.2f}')


