with open("datos.txt", "r", encoding="utf-8") as archivo:
resto = archivo.read()
print(":texto restante", repr(resto))
print("lectura al final:",repr(archivo.readline()))
archivo.seek(0)
for linea in archivo:
    print(linea.rstrip("\n"))
    