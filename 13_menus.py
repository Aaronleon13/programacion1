def main():

    opcion = 0

    print(f'''
    Selecciona una opcion:
    1. Agregar
    2. Eliminar
    3. Editar
    4. Salir
    ''')

    while opcion != 4:

        opcion = int(input('Selecciona una opcion: '))

        if opcion == 1:
            print('Agrega un item')
        elif opcion == 2:
            print('Eliminar un item')
        elif opcion == 3:
            print('Editar un item')
        elif opcion == 4:
            print('Saliste del programa')    
        else:
            print('Opcion invalida')     



if __name__ == "__main__":
    main()