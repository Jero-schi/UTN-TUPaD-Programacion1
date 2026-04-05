energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ''
forzar_cerradura = 0

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
  
  if alarma and tiempo <= 3:
    print('Se bloqueo el sistema por la alarma')
    break

  print(f'Energía: {energia} | Tiempo restante: {tiempo} minutos | Cerraduras abiertas: {cerraduras_abiertas} | Alarma: {"Activada" if alarma else "Desactivada"} | cerraduras forzadas: {forzar_cerradura}')

  print('1. Forzar cerradura (costo: -20 energía, -2 tiempo) \n2. Hackear panel  (costo: -10 energía, -3 tiempo) \n3. Descansar  (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)')

  opcion = input('Seleccione una acción: ')
  while not opcion.isdigit() or opcion not in ['1', '2', '3']:
    print('Opción inválida. Por favor, seleccione una opción válida.')
    opcion = input('Seleccione una acción: ')


  match opcion:
    case '1':
      if forzar_cerradura >= 2:
        print('Se trabo la cerradura, se activa la alarma!')
        alarma = True

      if not alarma:
        cerraduras_abiertas += 1

      if energia < 40:
        print('Riesgo de alarma. Ingrese un numero de 1 al 3')
        numero = input('Número: ')
        while not opcion.isdigit() or opcion not in ['1', '2', '3']:
          print('Número inválido. Por favor, ingrese un número válido.')
          numero = input('Número: ')
        
        if numero == '3':
          print('Alarma activada')
          alarma = True
      
      energia -= 20
      tiempo -= 2
      forzar_cerradura += 1

    case '2':
      for i in range(4):
        codigo = input(f'Ingrese una letra del código: ')
        while not codigo.isalpha() or len(codigo) != 1:
          print('Carácter inválido. Por favor, ingrese una letra válida.')
          codigo = input(f'Ingrese una letra del código: ')
        codigo_parcial += codigo
        print(f'Código parcial: {codigo_parcial}')

      if len(codigo_parcial) >= 8:
        print('Código completo hackeado, se abre la cerradura!')
        cerraduras_abiertas += 1
        codigo_parcial = ''

      energia -= 10
      tiempo -= 3
      forzar_cerradura = 0

    case '3':
      energia += 15
      if energia > 100:
        energia = 100
      tiempo -= 1
      if alarma:
        energia -= 10
      forzar_cerradura = 0

  if cerraduras_abiertas == 3:
    print('¡Felicidades! Has abierto todas las cerraduras y escapado con éxito.')
    break
  elif energia <= 0 or tiempo <= 0:
    print('Has fallado en escapar a tiempo o te has quedado sin energía. ¡Inténtalo de nuevo!')
    break