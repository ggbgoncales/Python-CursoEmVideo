nome=str(input('Digite seu nome completo: '))

dividido=nome.split()

print('Seu nome em letra maiscula é: {}'.format(nome.upper()))
print('Seu nome em letra minuscula é: {}'.format(nome.lower()))
print('Seu nome todo tem {} letras'.format(len(nome)-nome.count(' ')))
print('Seu primeiro nome é {} e ele tem {} letras'.format(dividido[0], len(dividido[0])))
