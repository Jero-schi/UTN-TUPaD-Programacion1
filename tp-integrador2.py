user = 'alumno'
password = 'python123'  
intentos = 1

input_user = input(f"Intento {intentos}/3 - Usuario: ")
input_password = input("Clave: ")

while input_user != user or input_password != password:
    print('Error: Credenciales invalidas')
    intentos += 1
    if intentos > 3:
        print('Cuenta bloqueada.')
        break
    input_user = input(f"Intento {intentos}/3 - Usuario: ")
    input_password = input("Clave: ")

print('1. Ver estado de inscripción\n 2. Cambiar clave\n 3. Mostrar mensaje motivacional\n 4. Salir')

opcion = input("Seleccione una opción: ")

while opcion != '4':
    match opcion:
        case '1':
            print("Estado de inscripción: Inscripto")
        case '2':
            nueva_clave = input("Ingrese su nueva clave (mínimo 6 caracteres): ")
            confir_clave = input("Confirme su nueva clave: ")
            while len(nueva_clave) < 6 or nueva_clave != confir_clave:
                print("Las claves no coinciden o no cumplen con el mínimo de caracteres. Por favor, intente nuevamente.")
                nueva_clave = input("Ingrese su nueva clave (mínimo 6 caracteres): ")
                confir_clave = input("Confirme su nueva clave: ")
            password = nueva_clave
            print("Clave actualizada exitosamente.")
        case '3':
            print("¡Sigue adelante, el esfuerzo siempre vale la pena!")
        case _:
            if not opcion.isdigit():
                print("Ingrese un numero valido")
            else:
                print("Opcion fuera de rango")

    print('\n 1. Ver estado de inscripción\n 2. Cambiar clave\n 3. Mostrar mensaje motivacional\n 4. Salir')
    opcion = input("Seleccione una opción: ")
