alunos = []
media = 0

with open('dados_alunos.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        line = line.replace('\n', '')
        aluno, curso, nota = line.split('#')
        media += float(nota)
        alunos.append((aluno, curso, float(nota)))

media = media / len(alunos)
alunos_ordenados_por_nota = sorted(alunos, key=lambda x: x[2])

print(f'Media da turma: {round(media, 2)}')
print(f'Maior nota: {alunos_ordenados_por_nota[-1][2]}({alunos_ordenados_por_nota[-1][0]})')
print(f'Menor nota: {alunos_ordenados_por_nota[0][2]}({alunos_ordenados_por_nota[0][0]})')
