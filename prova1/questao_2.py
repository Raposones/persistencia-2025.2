import pandas as pd

nomes = ['Luca Brasi', 'Peter CLemenza', 'Sal Tessio', 'Tom Hagen', 'Michael Corleone']
receitas = [12000, 17500, 14300, 16000, 19500]

associados = {}

for n in range(len(nomes)):
	associados[nomes[n]] = receitas[n]


ser = pd.Series(associados, index=nomes)
media = ser.mean()
maiores_media = ser[ser >= media]

print(ser)
print('\n')

print(f'Total arrecadado: {ser.sum()}')
print(f'Media: {media}')
print(f'Maior contribuinte: {ser.idxmax()}')
print(f'COntribuintes acima da média: \n{maiores_media}')