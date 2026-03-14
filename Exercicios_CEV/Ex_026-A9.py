f=str(input('Digite uma frase: ')).strip().upper()

print('A frase tem {} letras "a"'.format(f.count('A')))
print('A primeira letra "a" aparece na posição número: {}'.format(f.find('A')+1))
print('A ultima letra "a" aparece na posição número: {}'.format(f.rfind('A')+1))