celsios = input("Qual a temperatura ambiente: ")
temperatura = ""
for palavra in celsios:
    if palavra.isdigit() or palavra == ".":
        temperatura += palavra
temperatura = float(temperatura)

fahrenheit = 180*temperatura/100+32
print(f"{temperatura}°C em fahrenheit são: {fahrenheit}°F")