nome=str(input('Digite seu nome completo: ')).strip()

dividido=nome.split()

print('O primeiro nome é: {}'.format(dividido[0]))
#print('O ultimo nome é: {}'.format(dividido[-1]))
print('O ultimo nome é: {}'.format(dividido[len(dividido)-1]))