lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

name_operadot = input("Ingrese su nombre de operador: ")
while not name_operadot.isalpha():
    print("El nombre de operador no puede contener números o caracteres especiales. Por favor, ingrese un nombre válido.")
    name_operadot = input("Ingrese su nombre de operador: ")

print('1. Reservar turno\n 2. Cancelar turno\n 3. Ver agenda del dia\n 4. Ver resumen general\n 5. Cerrar sistema')
opcion = input("Seleccione una opción: ")

while opcion != '5':
    match opcion:
        case '1':
            dia = input("Ingrese el día para reservar el turno (1 para Lunes, 2 para Martes): ")
            while dia != '1' and dia != '2':
                print("Por favor, ingrese '1' para Lunes o '2' para Martes.")
                dia = input("Ingrese el día para reservar el turno (1 para Lunes, 2 para Martes): ")

            paciente = input("Ingrese el nombre del paciente: ")
            while not paciente.isalpha():
                print("El nombre del paciente no puede contener números o caracteres especiales. Por favor, ingrese un nombre válido.")
                paciente = input("Ingrese el nombre del paciente: ")
            
            if dia == '1':
                if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                    print("El paciente ya tiene un turno reservado para el lunes.")
                else:
                    if lunes1 == "":
                        lunes1 = paciente
                        print(f"Turno reservado para {paciente} el lunes.")
                    elif lunes2 == "":
                        lunes2 = paciente
                        print(f"Turno reservado para {paciente} el lunes.")
                    elif lunes3 == "":
                        lunes3 = paciente
                        print(f"Turno reservado para {paciente} el lunes.")
                    elif lunes4 == "":
                        lunes4 = paciente
                        print(f"Turno reservado para {paciente} el lunes.")
                    else:
                        print("No hay más turnos disponibles para el lunes.")
            elif dia == '2':
                if paciente == martes1 or paciente == martes2 or paciente == martes3:
                    print("El paciente ya tiene un turno reservado para el martes.")
                else:
                    if martes1 == "":
                        martes1 = paciente
                        print(f"Turno reservado para {paciente} el martes.")
                    elif martes2 == "":
                        martes2 = paciente
                        print(f"Turno reservado para {paciente} el martes.")
                    elif martes3 == "":
                        martes3 = paciente
                        print(f"Turno reservado para {paciente} el martes.")
                    else:
                        print("No hay más turnos disponibles para el martes.")

        case '2':
            dia = input("Ingrese el día para cancelar el turno (1 para Lunes, 2 para Martes): ")
            while dia != '1' and dia != '2':
                print("Por favor, ingrese '1' para Lunes o '2' para Martes.")
                dia = input("Ingrese el día para cancelar el turno (1 para Lunes, 2 para Martes): ")

            paciente = input("Ingrese el nombre del paciente: ")
            while not paciente.isalpha():
                print("El nombre del paciente no puede contener números o caracteres especiales. Por favor, ingrese un nombre válido.")
                paciente = input("Ingrese el nombre del paciente: ")

            if dia == '1':
                if paciente == lunes1:
                    lunes1 = ""
                    print(f"Turno cancelado para {paciente} el lunes.")
                elif paciente == lunes2:
                    lunes2 = ""
                    print(f"Turno cancelado para {paciente} el lunes.")
                elif paciente == lunes3:
                    lunes3 = ""
                    print(f"Turno cancelado para {paciente} el lunes.")
                elif paciente == lunes4:
                    lunes4 = ""
                    print(f"Turno cancelado para {paciente} el lunes.")
                else:
                    print("No se encontró un turno reservado para ese paciente el lunes.")
            elif dia == '2':
                if paciente == martes1:
                    martes1 = ""
                    print(f"Turno cancelado para {paciente} el martes.")
                elif paciente == martes2:
                    martes2 = ""
                    print(f"Turno cancelado para {paciente} el martes.")
                elif paciente == martes3:
                    martes3 = ""
                    print(f"Turno cancelado para {paciente} el martes.")
                else:
                    print("No se encontró un turno reservado para ese paciente el martes.")

        case '3':
            dia = input("Ingrese el día para ver la agenda (1 para Lunes, 2 para Martes): ")
            while dia != '1' and dia != '2':
                print("Por favor, ingrese '1' para Lunes o '2' para Martes.")
                dia = input("Ingrese el día para ver la agenda (1 para Lunes, 2 para Martes): ")

            if dia == '1':  
                print("Agenda del lunes:")
                print(f"Turno 2: {lunes2 if lunes2 != '' else 'Libre'}")
                print(f"Turno 1: {lunes1 if lunes1 != '' else 'Libre'}")
                print(f"Turno 3: {lunes3 if lunes3 != '' else 'Libre'}")
                print(f"Turno 4: {lunes4 if lunes4 != '' else 'Libre'}")
            elif dia == '2':
                print("Agenda del martes:")
                print(f"Turno 1: {martes1 if martes1 != '' else 'Libre'}")
                print(f"Turno 2: {martes2 if martes2 != '' else 'Libre'}")
                print(f"Turno 3: {martes3 if martes3 != '' else 'Libre'}")
        case '4':
            turnos_lunes = 0
            turnos_martes = 0
            if lunes1 != "": turnos_lunes += 1
            if lunes2 != "": turnos_lunes += 1
            if lunes3 != "": turnos_lunes += 1
            if lunes4 != "": turnos_lunes += 1
            if martes1 != "": turnos_martes += 1
            if martes2 != "": turnos_martes += 1
            if martes3 != "": turnos_martes += 1
            print(f"Resumen general: \n - Turnos lunes: {turnos_lunes}\n - Turnos libres lunes: {4 - turnos_lunes}\n - Turnos martes: {turnos_martes}\n - Turnos libres martes: {3 - turnos_martes}\n - Dia con mas turnos: {'Lunes' if turnos_lunes > turnos_martes else 'Martes' if turnos_martes > turnos_lunes else 'Empate'}")

        case _:
            if not opcion.isdigit():
                print("Ingrese un numero valido")
            else:
                print("Opcion fuera de rango")

    print('\n 1. Reservar turno\n 2. Cancelar turno\n 3. Ver agenda del dia\n 4. Ver resumen general\n 5. Cerrar sistema')
    opcion = input("Seleccione una opción: ")