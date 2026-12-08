cliente= input("nombre:").strip()
cantidad=int(input("cantidad:"))
precio=float(input("precio por unidad"))
subtotal=precio*cantidad
print(f"{cliente}|subtotal|{subtotal:.2f}")