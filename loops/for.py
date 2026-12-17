num = [1, 2, 3, 4, 5]

for i in num:
    print(i, end= "")
#ele basicamente da um print em cada um dos itens da lista usando "i"
#entao ele imprimi primeiro i = 1 depois i = 2...

#como usar break
print("")
for j in num:
    if j == 3:
        print("aqui esta o três")
        break
    print(j)

#como usar o continue
print("")
for x in num:
    if x == 3:
        print("aqui esta o três")
        continue
    print(x)

# principal diferença é que o break ele para quando a condição se realizar
# e o continue ele não para quando a condição se realiza

#mostrando for e usando ele com range
for i in range(0, 10, 2):
    print(i) # primeiro valor no range serve para falar onde começa no caso em 0
             # segundo valor serve para falar o limite ou seja até 10
             # terceiro valor serve para dizer de quanto em quanto esta indo no caso ali de 2 em 2

#percorrendo uma lista:
for i in num(0, 4, 2):
    print(i, end=" ")