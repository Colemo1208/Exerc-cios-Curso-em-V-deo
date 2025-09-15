metro = float(input("Digite uma distácia em metros: "))
# centimetro = metro/100
# decimetro = metro/10
# decametro = metro*10
# hectometro = metro*100
# kilometro = metro*1000

conversoes = {"centimetro":metro*100, "decimetro":metro*10, "decametro":metro/10, "hectometro":metro/100, "kilometro":metro/1000 }
for unidade,valor in conversoes.items():
    print(f"{metro} metros em {unidade} = {valor} {unidade}")