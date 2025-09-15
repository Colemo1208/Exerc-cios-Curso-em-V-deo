coisa = input("digite algo: ")
dicionario = {"o tipo primitivo desse valor é":type(coisa), "só tem espaços":(coisa.isspace()), "é um número": (coisa.isnumeric()), "é alfabetico": (coisa.isalpha()), "é alfanumerico": (coisa.isalnum()), "está em maiuscula": (coisa.isupper()), "está em minuscula": (coisa.islower()), "está capitalizado": (coisa.istitle())}
for frase,dado in dicionario.items():
    print("{}: {}".format(frase, dado))




