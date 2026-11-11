#Faça um programa que imprima na tela os números de 1 a 20, um abaixo do outro.
# Depois modifique o programa para que ele mostre os números um ao lado do outro.

for i in range (1,21):
    print(i, end= ' ')

numeros = ' '
for c in range (1,21):
    numeros += f'{c}'  # o "f" transformou a variavel "c" em string,tornando possivel a sintaxe.                              (eu acho q foi isso...)
    
print(numeros)





