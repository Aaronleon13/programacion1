def calcular_promedio(calificaciones):
    suma = 0

    for calificacion in calificaciones:
        suma += calificacion
    
    return suma / len(calificaciones)

def obtener_estado(promedio):
    if promedio >= 70:
        return "Aprobado"
    else:
        return "Reprobado"