entrada_d = input("quantos dias vc ficou com o carro: ")
dias = ""
entrada_km = input("quantos kilometros vc percorreu com o carro: ")
km = ""

for numbers in entrada_d:
    if numbers.isdigit():
        dias += numbers
for numbers in entrada_km:
    if numbers.isdigit() or numbers == ".":
        km += numbers

dias = int(dias)
km = float(km)


preco_total = 60*dias + 0.15*km
print(f"O preço total à pagar é: {preco_total}")