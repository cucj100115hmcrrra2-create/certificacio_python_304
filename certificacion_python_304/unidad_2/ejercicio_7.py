def calcular_subtotal(precio_1, precio_2, precio_3):
    subtotal = precio_1 + precio_2 + precio_3
    return subtotal

def calcular_iva(subtotal):
    iva = subtotal * 0.16
    return iva

def calcular_venta_total(subtotal, iva):
    total = subtotal + iva
    return total


subtotal = calcular_subtotal(10, 20, 30)
iva = calcular_iva(subtotal)
total = calcular_venta_total(subtotal, iva)

print(f"Subtotal: {subtotal}")
print(f"IVA (16%): {iva}")
print(f"Venta Total: {total}")

