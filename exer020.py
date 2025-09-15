'''
O mesmo professor do desafio 019 quer sortear a 
ordem de apresentação de trabalhos dos alunos. 
Faça um programa que leia o nome dos quatro alunos 
e mostre a ordem sorteada.'''

from random import shuffle


alunos = input("Digite o nome dos alunso separados por vírgula: ")
lista_formatada = [aluno.strip() for aluno in alunos.split(",")]
shuffle(lista_formatada)
print(lista_formatada)