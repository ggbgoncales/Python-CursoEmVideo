nome=str(input('Qual o seu nome? ')).strip().upper()
if nome=='GUILHERME':
    print('Que nome lindo você tem!')
else:
    print('Seu nome é tão normal!')    
print('Bom dia, {}'.format(nome).title())    