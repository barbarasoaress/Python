"""
Calculo IMC
"""

nome = 'Bárbara Soares'
altura = 1.75
peso = 75
imc = peso / altura ** 2


linha_3 = f'{imc:.2f}' # duas casas decimais

print(nome, 'tem', altura, 'de altura,')
print('pesa', peso, 'quilos e seu IMC é:')
print(linha_3)