#Heladeria

vainilla=0
chocolate=0
fresa=0

for i in range (5):
    print("1.Vainilla")
    print("2.Chocolate")
    print("3.Fresa")
    sabor = int(input("Buen dia, apreciado usuario. ¿Que helado desea degustar hoy?"))
    if sabor == 1:
        vainilla+=1
    elif sabor == 2:
        chocolate+=1
    elif sabor == 3:
        fresa+=1
print(f"el cliente pidio: {vainilla} helados de vainilla, chocolate:{chocolate} helados de chocolate, :{fresa} helados de fresa, gracias por su compra, que le vaya bien")





    