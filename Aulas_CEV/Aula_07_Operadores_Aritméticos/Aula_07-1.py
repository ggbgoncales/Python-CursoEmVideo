# OPERAÇÕES:

# 5 + 2 == 7 (Soma)
# 5 - 2 == 3 (Subtração)
# 5 * 2 == 10 (Multiplicação)
# 5 / 2 == 2,5 (Divisão)
# 5 ** 2 == 25 (Potência)
# 5 // 2 == 2 (Divisão Inteira)
# 5 % 2 == 1 (Resto da Divisão)

# ORDEM DE PRECEDÊNCIA:

# 1. () (Parênteses)
# 2. ** (Potência)
# 3. *;  /;  //;  %; (Multiplicação; Divisão; Divisão Inteira; Resto da Divisão;)(Seguir a ordem da expressão)
# 4. +;  -;  (Soma; Subtração;)(Seguir a ordem da expressão)

# print('='*20)

# nome=input('Qual o seu nome?')
# print('Seja bem vindo {:^20}!'.format(nome))

n1=int(input('Digite um valor: '))
n2=int(input('Digite outro valor: '))
s=n1+n2
m=n1*n2
d=n1/n2
di=n1//n2
e=n1**n2
print('A soma é: {}, \n a multiplicação é: {}, a divisão é: {:.3f}'.format(s,m,d), end=' ')
print('A Divisão Inteira é: {}, a potência é: {}'.format(di,e))