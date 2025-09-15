#Catetos e hiopotenusas

cateto_oposto = float(input("O valor do cateto oposto"))
cateto_adjacente = float(input("O valor do cateto adjacente"))

hipotenusa = (cateto_oposto**2 + cateto_adjacente**2)**(1/2)
print(hipotenusa)