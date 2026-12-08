with open("asistentes.txt", "r", encoding="utf-8") as archivo:
# lee solo la primera linea
primera = archivo.readline()
print("primer linea:", repr(primera))
# 