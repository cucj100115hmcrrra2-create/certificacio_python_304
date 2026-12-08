"""intentar eliminar un archivo y avisa si el archivo no existe"""
import os
try:
    #busca el archivo en la carpeta de trabajo
    #he intenta eliminarlo
    os.remove("borrador.txt")
except FileNotFoundError:
    print("el archivo ya existe")