''' Um professor quer sortear um dos seus 4 alunos para apagar o quadro.
Faça um programa que ajude ele, lendo o nome dos alunos e escrevendo na tela
o nome do escolhido.'''

from random import choice
turma = []

a0 = input("Nome aluno 1")
a1 = input("Nome aluno 2")
a2 = input("Nome aluno 3")
a3 = input("Nome aluno 4")

turma.append(a0)
turma.append(a1)
turma.append(a2)
turma.append(a3)


selecionado = choice(turma)
print(selecionado)