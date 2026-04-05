vida_gladiador = 100
vida_enemigo = 100
pociones = 3
ataque_pesado = 15
ataque_enemigo = 12
turno = True

print('--- BIENVENIDO A LA ARENA ---')
name_gladiador = input("Nombre del gladiador: ")

while not name_gladiador.isalpha():
    print("El nombre del gladiador no puede contener números o caracteres especiales. Por favor, ingrese un nombre válido.")
    name_gladiador = input("Nombre del gladiador: ")

print('=== INICIO DEL COMBATE ===')

while vida_gladiador > 0 and vida_enemigo > 0:
    if turno:
        print(f'{name_gladiador} (HP:{vida_gladiador}) vs Enemigo: (HP:{vida_enemigo}) | Pociones disponibles: {pociones}')

        print('Elige accion:\n1. Ataque pesado \n2. Rafaga veloz \n3. Curar')
        opcion = input('Seleccione una acción: ')
        while not opcion.isdigit() or opcion not in ['1', '2', '3']:
            print('Opción inválida. Por favor, seleccione una opción válida.')
            opcion = input('Seleccione una acción: ')

        match opcion:
            case '1':
                if vida_enemigo < 20:
                    print('>> ¡Ataque crítico!')
                    vida_enemigo -= ataque_pesado * 1.5
                    print(f'> Atacaste al enemigo por {ataque_pesado * 1.5} puntos de daño.')
                else:
                    vida_enemigo -= ataque_pesado
                    print(f'> Atacaste al enemigo por {ataque_pesado} puntos de daño.')
                turno = False
            case '2':
                print('>> Rafaga de golpes!') 
                for i in range(3):
                    vida_enemigo -= 5
                    print('Golpe conectado por 5 puntos de daño.')
                turno = False
            case '3':
                print('>> Usando pocion de curación...')
                if pociones > 0:
                    vida_gladiador += 30
                    pociones -= 1
                else:
                    print('No quedan pociones.')
                turno = False
    else:
        vida_gladiador -= ataque_enemigo
        print(f'>> El enemigo te atacó por {ataque_enemigo} puntos de daño.')
        turno = True
        print('=== NUEVO TURNO ===')

if vida_gladiador <= 0:
    print('DERROTA. Has caido en combate')
else:    
    print(f'VICTORIA. {name_gladiador} ha ganado la batalla')