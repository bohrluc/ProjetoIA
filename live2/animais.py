perguntas=[['Seu animal gosta de banana?','macaco']]

while True:
    print(' Pense num animal')
    acertou=False
    for pergunta in perguntas:
        resposta=input(f'{pergunta[0]}')
        if resposta.lower=='s':
            print(f'Você pensou em{pergunta[1]} !')
            acertou=True
            break

  
animal=input('Desisto!,em qual animal você pensou?')
novapergunta=input('Qual pergunta você faria para diferenciar esse animal? ')  
perguntas.append([novapergunta,animal])  

resposta=input(' Que jogar novamente? (s/n)')
if resposta.lower () != 's':
   break   
