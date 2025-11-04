"""
Estou utilizando a variavel html_content como html diretamente no código python,
pois não consegui usar o BeautifulSoup com arquivo externo (fiz a prova no computador do laboratório)
"""

import requests
from bs4 import BeautifulSoup
import json


html_content = """
<table>
    <thead>
        <tr>
          <th scope="col">Jogador 1</th>
          <th scope="col">Jogador 2</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>pedra</td>
          <td>tesoura</td>
        </tr>
        <tr>
          <td>papel</td>
          <td>pedra</td>
        </tr>
        <tr>
          <td>pedra</td>
          <td>pedra</td>
        </tr>
        <tr>
          <td>tesoura</td>
          <td>tesoura</tr>
        </tr>
        <tr>
            <td>tesoura</td>
            <td>papel</td>
          </tr>
      </tbody>  
</table>
"""

soup = BeautifulSoup(html_content, 'html.parser')
table = soup.find('table')
rows = table.find_all('tr')

data = []
for row in rows[1:]:
    for cell in row.find_all('td'):
        data.append(cell.text.strip())

jogadas = []
for i,k in zip(data[0::2], data[1::2]):
    jogadas.append((i, k))

vitorias_jg1 = 0

for jogo in jogadas:
    if jogo[0] == 'pedra' and jogo[1] == 'tesoura': vitorias_jg1 += 1
    elif jogo[0] == 'papel' and jogo[1] == 'pedra': vitorias_jg1 += 1
    elif jogo[0] == 'tesoura' and jogo[1] == 'papel': vitorias_jg1 += 1

print(f'Jogador 1 venceu {vitorias_jg1} vezes')




    