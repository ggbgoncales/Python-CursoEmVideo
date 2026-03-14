cidade=str(input('Digite o nome de uma cidade: ')).strip().title()

print('Essa cidade começa com a palavra Santo? {}'.format('Santo' in cidade[:5]))