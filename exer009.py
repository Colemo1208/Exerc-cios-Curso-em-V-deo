num = float(input("Digite um valor para a tabuada: "))
multiplicadores = [1,2,3,4,5,6,7,8,9,10]
print("----------------")
for i in multiplicadores:
    print(f"{num} x {i:2} = {num*i}")
print("----------------")