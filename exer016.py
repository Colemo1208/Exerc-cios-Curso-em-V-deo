#MUNDO 1-"Quebrando um Número"
#1-adicionar um numero; 2-ler somente a parte inteira

num = (input("Digite um numero fracionario aqui. Não se esqueça de usar o ponto \n"))
formated_num = ""
for i in num:
    if i.isdigit():
      formated_num += i
    else:
       break
formated_num = int(formated_num)
print(f"a parte inteira é:{formated_num}")