nombre = input("ingresa tu nombre:")
grupo = input("ingresa tu grupo:")
promedio = input("ingresa tu promedio:")
with open("datos.txt","x",encoding="utf-8") as archivo:
    archivo.write("nombre:"+ nombre + "\n")
    archivo.write("nombre:"+ grupo + "\n")
    archivo.write("nombre:"+ promedio + "\n")
print("archivo creado")
with open("datos.txt", "r", encoding="utf-8") as archivo:
resto = archivo.read()
print(":texto restante", repr(resto))
print("lectura al final:",repr(archivo.readline()))
archivo.seek(0)
for linea in archivo:
    print(linea.rstrip("\n"))