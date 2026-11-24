from calculos import calcular_promedio, obtener_estado


def solicitar_calificaciones():
    calificaciones = []

    for contador in range(3):
        calificacion = float(input(f"Ingrese la calificacion {contador + 1}: "))
        calificaciones.append(calificacion)

    return calificaciones

def main():
    nombre = input("Nombre del estudiante: ")

    calificaciones = solicitar_calificaciones()

    promedio = calcular_promedio(calificaciones)
    estado = obtener_estado(promedio)

    print("\n--- Resultado ---")
    print(f"Estudiante: {nombre}")
    print(f"Calificaciones: {calificaciones}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Estado: {estado}")

if __name__ == "__main__":
    main()