'''a=b=c=d= 0
carros = ['Toyota','BYD','Ford','Hyundai']
numeros= [12,15,22]
var=[a, b, c,d]
print(len(var))
lista= []

print(len(lista))
if 'BYD' in carros:
    print('Quero um BYD')

else:
    print('Não quero comprar')'''

# in = verifica se o elemento provido esta contidos nas lista

'''Produtos=['Salame','Tomate','Cebola','Abacaxi']

Desejo= input('Qual produto deseja comprar: ?')

if Desejo in Produtos:
    print(f'O produto "{Desejo}" esta em estoque') 

else:
    print(f'Produto {Desejo} esta fora de estoque ou não existe!!')


for i in Produtos:
    print(i)'''


'''Times =['Corinthians','Palmeiras','Flamengo','Paysandu','Sporte','Santos','Curitiba','Cruzeiro','Fluminense','Mirasol','Vasco','Atletico','Bragantino','Bahia','Internacional','Botafogo','Chapecoense','Remo','Gremio','Vitoria']

print('Os primeiros colocados são :', Times[0:6])

print('Os do sul americano são :', Times[6:12])

print('Os Rebaixados foram:', Times[-4:])

print(f'A posição do Atletico é {Times.index('Atletico') +1}° Colocado ')'''

#--=---=--=--=--=--=--=--=--==---=---=---==---==---=---=---=-=----=-=---=-=---=----=-----==-=-=-

'''compras = []

compras.append('Pão')

print(compras)

compras.extend(['Leite','laranja'])

print(compras)

compras.insert(0,'Feijão')

print(compras)
Filmes = []
for i in range (5):
    Filmes.append(input('Qual filmes deseja assistir esse ano?:'))

for c in Filmes:
    print(f'Os filmes na lista são {c}')
'''
Series = []
S = 0
while S != 'FIM' :
    S = input('Digite a serie que deseja adicionar a lista:').upper()
    Series.append(S)

print('Os Series na lista são :')   
for t in Series:
    print(t)
