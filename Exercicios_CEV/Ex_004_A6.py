#  Faça um programa que leia algo pelo teclado e mostre na tela o seu tipo primitivo e todas as informações possíveis sobre ele.

w=input('Digite algo: ')

print('O seu tipo primitivo desse valor é: {}'.format(type(w)))
print('Esse valor é um número: {}'.format(w.isnumeric()))
print('Esse valor só tem espaçoes: {}'.format(w.isspace()))
print('É alfabetico: {}'.format(w.isalpha()))
print('É alfanúmerico: {}'.format(w.isalnum()))
print('Esta em maiusculo: {}'.format(w.isupper()))
print('Esta em minusculo: {}'.format(w.islower()))
print('Esta capitalizado: {}'.format(w.istitle()))