m=float(input('Digite um valor (metros): '))

cm=m*100
mm=m*1000
km=m/1000

print('{}m corresponde a {:.2f}cm e {:.2f}mm'.format(m,cm,mm))
print('{}m corresponde a {:.2f}km'.format(m,km))