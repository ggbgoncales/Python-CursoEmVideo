dist=float(input('Qual a distancia da viagem em km? '))
if dist<=200:
    print('O valor da passagem é: R${:.2f}'.format(dist*0.50))
else:
    print('O valor da passagem é: R${:.2f}'.format(dist*0.45))    