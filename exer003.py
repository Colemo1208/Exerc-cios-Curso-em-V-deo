
while True:
    num1 = float(input("Digite um numero: "))
    num2 =float(input("Digite mais um: "))
    opção = input("Vc deseja seguir? \n")
    if opção == "sim":
        break

print("escolha sua operação")
opções = {"somar":1,"subtrair":2,"multiplicar":3,"dividir":4}
for op,value in opções.items():
    print(f"{op} = {value}")

operação_escolhida = int(input("Digite aqui sua opção: "))


if operação_escolhida == 1:
    resultado = num1+num2
    print(f"{num1} + {num2} = {resultado} ")
    
elif operação_escolhida == 2:
    resultado = num1-num2
    print(f"{num1} - {num2} = {resultado} ")
    
elif operação_escolhida == 3:
    resultado = num1*num2
    print(f"{num1} x {num2} = {resultado} ")
    
elif operação_escolhida == 4:
    resultado = num1/num2
    print(f"{num1} / {num2} = {resultado} ")
    
else:
    print("Você não escolheu uma opção")
           
        

