def resumir_calificuaciones(calificaciones):
    menor=min(calificaciones)
    mayor=max(calificaciones)
    promedio=sum(calificaciones)/ len(calificaciones)
    return menor,mayor,promedio
minima,maxima,media=resumir_calificuacion([80,90,100])