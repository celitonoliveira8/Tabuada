welcome = input('Bem vindo ao seu criador de tabuada! Vamos aprender? Aperte ENTER para iniciar')
while True:
    try:
        p = int(input('Digite um número que vamos estudar: '))
        break
    except ValueError:
        print('já viu tabuada de letra? Digite apenas número, animal.')
print(f'A tabuada de {p} é:')
for i in range(1, 11):
    print(f'{p} x {i} = {p * i}')


#print(f'A tabuada de {p} é:\n'
#      f'{p} x 1 = {p * 1}\n'
#      f'{p} x 2 = {p * 2}\n'
#      f'{p} x 3 = {p * 3}\n'
#      f'{p} x 4 = {p * 4}\n'
#      f'{p} x 5 = {p * 5}\n'
#      f'{p} x 6 = {p * 6}\n'
#      f'{p} x 7 = {p * 7}\n'
#      f'{p} x 8 = {p * 8}\n'
#      f'{p} x 9 = {p * 9}\n'
#      f'{p} x 10 = {p * 10}\n')
