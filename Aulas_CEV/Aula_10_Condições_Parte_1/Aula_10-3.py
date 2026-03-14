n1=float(input('Digite a nota do primeiro bimestre: '))
n2=float(input('Digite a nota do segundo bimestre: '))
n3=float(input('Digite a nota do terceiro bimestre: '))
n4=float(input('Digite a nota do quarto bimestre: '))

m=(n1+n2+n3+n4)/4

print('A sua média foi: {:.1f}'.format(m))
if m>=6.0:
    print('Aprovado!')
else:
    print('Reprovado!')
        