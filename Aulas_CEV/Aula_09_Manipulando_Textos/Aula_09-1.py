frase=('Curso em Video Python')

print(frase[3])  # mostra o caractere na posição 3 da frase (Python começa no índice 0)
print(frase[3:13])  # mostra os caracteres da posição 3 até a 12 (13 não entra)
print(frase[:13])  # mostra do início da string até a posição 12
print(frase[13:])  # mostra da posição 13 até o final da string
print(frase[1:15:2])  # mostra da posição 1 até a 14 pulando de 2 em 2 caracteres
print(frase[::3])  # mostra a frase inteira pulando de 3 em 3 caracteres
print(frase[9::3])  # começa na posição 9 e vai até o final pulando de 3 em 3
print(len(frase))  # mostra o tamanho da string (quantidade de caracteres)
print(len(frase.strip()))  # strip remove espaços no começo e no fim da string
print(frase.count('o',0,13))  # conta quantas letras 'o' existem entre as posições 0 e 12
print(frase.find('deo'))  # procura onde começa a sequência "deo" na frase
print(frase.find('Android'))  # tenta achar "Android"; se não existir retorna -1
print(frase.upper().count('O'))  
# upper() transforma tudo em maiúsculo
# depois count conta quantos 'O' existem
print('Curso'in frase)  # verifica se a palavra "Curso" existe na frase (True ou False)
print(frase.replace('Python','Android'))  # substitui a palavra "Python" por "Android"
print(frase.upper())  # transforma toda a string em MAIÚSCULO
print(frase.lower())  # transforma toda a string em minúsculo
print(frase.capitalize())  # deixa apenas a primeira letra da frase maiúscula
print(frase.title())  # deixa a primeira letra de cada palavra maiúscula
print(frase.split())  # separa a frase em palavras criando uma lista
dividido=frase.split()  # salva essa lista de palavras dentro da variável "dividido"
print(dividido[3])  # mostra a quarta palavra da lista (índice começa em 0)
print(dividido[2][3])  
# pega a terceira palavra da lista
# depois pega o caractere de índice 3 dessa palavra
print('''continua sendo o padrão ouro para quem não quer perder tempo.
Ele transforma URLs diretamente em MP3 ou MP4 com uma interface
extremamente limpa e sem distrações.''')
# string de múltiplas linhas (usando três aspas)


'''
frase=('   Aprenda Python  ')

print(frase.strip())
print(frase.rstrip())
print(frase.lstrip())
'''

'''
print(frase.join())
'''