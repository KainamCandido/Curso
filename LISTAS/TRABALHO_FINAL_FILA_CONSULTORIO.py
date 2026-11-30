nomePaci= []
idadePaci= []
indicePaciChegada = 0

paci = int(input('Quantos clientes serão atendidos hj?'))

# O contador ira rodar de acordo com  aquantidade de clientes
for c in range(paci):
    nome = input('Qual nome do pasciente ?')
    idade = int(input('Qual a idade do pasciente?'))
    
 #Se a idade selecionada for menor de 0 ira dar como invalida,e ira pedir uma nova idade
    while idade <= 0:
            print('idade invalida!')
            print('Tente novamente')
            idade = int(input('Qual a idade do pasciente?'))

#Se a idade for maior que 60 anos, sera inserido na frente dos demais cleintes,mas sera respeitada a ordem de chegada!!      
    if idade > 60:
        idadePaci.insert(indicePaciChegada,idade)
        nomePaci.insert(indicePaciChegada,nome)
        indicePaciChegada += 1

#senão sera inserida normalmente na lista       
    else:
        idadePaci.append(idade)
        nomePaci.append(nome)

print('A lista de pascientes é:')

#Mostra a lista de pascientes
for i in range (paci):
    print(f'Nome: {nomePaci[i]} // Idade : {idadePaci[i]}')
    print('--='*5)

print('INICIO DO EXPEDIENTE!!!!')
print('--='*10)

#Enquanto a lista de pacientes tiver no minimo 1 paciente o codigo ira perguntar ao usuario se ele gostaria de atender ao primeiro paciente da lisata.
while paci > 0:
    atendimento = input(f'Deseja atender o paciente {nomePaci[0]}?').lower()

#Se aceitar atender ao pacientee ele ira atendelo e logo apos,ira removelo da lista.
    while atendimento not in ['sim','nao']: 
        print('Resposta invalida!!')
        atendimento = input(f'Deseja atender o paciente {nomePaci[0]}?').lower()
           
    if atendimento == 'sim':
        idadePaci.remove(idadePaci[0])
        nomePaci.remove(nomePaci[0])
        paci -= 1
    
    if paci > 0: 
        print('A lista de pascientes é:')

#Mostra  lista novamente,porem sem o paciente atendido anteriormente
    for k in range (paci):
        print(f'Nome: {nomePaci[k]} // Idade : {idadePaci[k]}')
        print('--='*5)
           

print('DIA ENCERRADO!!!!')
