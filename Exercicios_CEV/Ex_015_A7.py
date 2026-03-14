dias=int(input('Por quantos dias esse carro foi alugado? '))
km=float(input('Quantos km foram percorridos com o carro? '))

total=(km*0.15)+(dias*60)

print('O valor total do aluguel desse carro foi de: R${:.2f}'.format(total))