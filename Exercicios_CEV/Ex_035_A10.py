r1=float(input('Digite o tamanho da primeira linha: '))
r2=float(input('Digite o tamanho da segunda linha: '))
r3=float(input('Digite o tamanho da terceira linha: '))

if r1+r2>r3 and r1+r3>r2 and r2+r3>r1:
    print('Essas medidas formam um triângulo')
else:
    print('Essas medidas NÃO formam um triângulo') 