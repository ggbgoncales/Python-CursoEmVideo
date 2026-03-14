'''
n=str(input('Digite um número entre 0 e 9999: '))
n=n.zfill(4)

print('O número escolhido foi: {}'.format(n))

print('Unidade: {}'.format(n[3]))
print('Dezena: {}'. format(n[2]))
print('Centena: {}'.format(n[1]))
print('Milhar {}'.format(n[0]))

n = int(input('Digite um número entre 0 e 9999: '))

u = n // 1 % 10
d = n // 10 % 10
c = n // 100 % 10
m = n // 1000 % 10

print('Unidade: {}'.format(u))
print('Dezena: {}'.format(d))
print('Centena: {}'.format(c))
print('Milhar: {}'.format(m))
'''

n = int(input('Digite um número entre 0 e 9999: '))

print('O número escolhido foi: {}'.format(n))

u=n//1%10
d=n//10%10
c=n//100%10
m=n//1000%10

print('Unidade: {}'.format(u))
print('Dezena: {}'. format(d))
print('Centena: {}'.format(c))
print('Milhar {}'.format(m))