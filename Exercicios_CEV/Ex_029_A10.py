vel=float(input('Qual a velocidadedo carro? '))
if vel>80:
    print('MULTADO! Você excedeu o limite de 80km/h')
    multa=(vel-80)*7
    print('Você devera pagar uma multa de {:.2f} reais'.format(multa))
print('Tenha um bom dia, dirija com segurança!')