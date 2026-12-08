carrito=[]
n_productos=int(input("ingresa el numero de productos:"))
for i in range(n_productos):
    producto=input("ingresa el producto a tu carrito")
    carrito.append(producto)
    print("lista creada correctamente")
    carrito[0]
    print(f"tu carrito contiene{carrito}")
    print(carrito[0])
    print(carrito[1])
    print(carrito)