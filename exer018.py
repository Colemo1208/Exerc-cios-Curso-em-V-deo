''' faça um programa que leia um ângulo qualquer e leia 
o seno, cosseno e tangente desse ângulo'''

import math

x = float(input("Digite um ângulo: "))
print("\n")
x = math.radians(x)
cos = math.cos(x)
sin = math.sin(x)
tan = math.tan(x)
print(f"Cos: {cos:.2f}")
print(f"Sen: {sin:.2f}")
print(f"Tan: {tan:.2f}")