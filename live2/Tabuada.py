contador= 1
numero=int(input('Digite o número para tabuada:'))

while contador <= 10:
    resultado=numero * contador
    print(f'{numero} x {contador}={resultado}')
    contador +=1
