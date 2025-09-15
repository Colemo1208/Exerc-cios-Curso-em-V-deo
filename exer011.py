#2metros quadrados precisa de um litro de tinta
altura = float(input("digite a altura da sua parede: "))
comprimento = float(input("digite o comprimento da sua parede: "))

area = comprimento*altura
tinta = area/2
print(f"A area da sua parede é: {area}m\u00b2")
print(f"vc precisará de: {tinta}L ")