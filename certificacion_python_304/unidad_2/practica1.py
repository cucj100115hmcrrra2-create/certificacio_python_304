def promedio_calificaciones(calificaciones):
    return sum(calificaciones)/4

cal1 = float(input("ingresa la primera calificacion:"))
cal2 = float(input("ingresa la segunda calificacion:"))
cal3 = float(input("ingresa la tercera calificacion:"))
cal4 = float(input("ingresa la cuarta calificacion:"))


print(promedio_calificaciones([cal1,cal2,cal3,cal4]))  