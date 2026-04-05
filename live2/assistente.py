print('Ola sua Rina sua assistente. O que você quer fazer hoje ?')
comando=input('Digite o comando:')
match comando:
    case 'oi' | 'ola':
        print('oi como você esta?')
    case 'tchau':
        print('tchau começa com você')
    case 'piada':
        print('sabe qual é o padroeiro das pessoas que trabalham com TI? O São Login')
    case 'clima':
        print('Está muito quente!!! Deve ter passado de 40 graus ')
    case _:
        print('Desculpe, não entendi o comando')

    