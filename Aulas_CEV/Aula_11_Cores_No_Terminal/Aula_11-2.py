print('\033[0;30;41mOla Mundo!\033[m')  # 0 = estilo padrão (reset), 30 = texto preto, 41 = fundo vermelho

print('\033[4;33;44mOla Mundo!\033[m')  # 4 = texto sublinhado, 33 = texto amarelo, 44 = fundo azul

print('\033[1;35;43mOla Mundo!\033[m')  # 1 = texto em negrito, 35 = texto roxo/magenta, 43 = fundo amarelo

print('\033[30;42mOla Mundo!\033[m')    # 30 = texto preto, 42 = fundo verde (sem estilo adicional)

print('\033[mOla Mundo!\033[m')         # sem códigos de estilo → texto padrão do terminal

print('\033[7;30mOla Mundo!\033[m')     # 7 = cores invertidas (inverte fundo e texto), 30 = texto preto

v1=int(input('Digite um valor: '))
v2=int(input('Digite outro valor: '))

s=v1+v2

print('A soma de \033[4;32m{}\033[m e \033[4;35m{}\033[m é \033[1;30;41m{}\033[m!'.format(v1,v2,s))
print('A soma de {}{} e {}{} foi finalizada!'.format('\033[41;30;7m' , v1 , v2 , '\033[m'))