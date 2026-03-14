# import math
from math import radians, sin, cos, tan

ang=float(input('Digite o valor do angulo: '))

s=sin(radians(ang))
c=cos(radians(ang))
t=tan(radians(ang))

print('O seno do angulo de {}° é: {:.3f}'.format(ang,s))
print('O cosseno do angulo de {}° é: {:.3f}'.format(ang,c))
print('A tangente do angulo de {}° é: {:.3f}'.format(ang,t))