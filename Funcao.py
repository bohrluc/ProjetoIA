#Atraves das funções eu consigo reaproveita codigos
#def olaMundo(): #Define a função o def e crio a função sem parametro olaMundo()
    #print('Ola mundo!')

#olaMundo()  #chama a função

def olaPessoa(nome):
    print(f'Ola,{nome}')
olaPessoa("Andre")    

def dobro(numero):
    return numero *2
print(dobro(5))

def multiplicadoisnumero(a,b):
    """" Multiplicar dois numeros"""
    return a*b
print(multiplicadoisnumero(3,6))

x=5 # variavel global
def soma():
    x=10 # variavel local
    print(x)
    return x+1
soma()
print(x)