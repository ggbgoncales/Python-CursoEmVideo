alt=float(input('Qual a altura da parede (metros): '))
lar=float(input('Qual a largura da parede (metros): '))

area=alt*lar
tinta=area/2

print('As dimensões é {:.2f}m X {:.2f}m e a area da parede é de {:.3f}m2!'.format(lar,alt,area))
print('Vai precisar de {:.2f} litros de tinta para essa parede!'.format(tinta))