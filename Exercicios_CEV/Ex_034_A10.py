salario=float(input('Digite o salário a calcular o aumento: '))
aumento=salario+salario*(10/100)
if salario>1250:
    print('O salário com aumento é: R${:.2f}'.format(aumento))
else:
    print('O salário agora é de R${:.2f}'.format(salario+salario*(15/100)))