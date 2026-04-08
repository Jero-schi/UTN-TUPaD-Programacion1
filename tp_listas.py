# Ejercicio 1
notas = []
promedio = 0
nota_mayor = 0
nota_menor = 0

for i in range(10):
  nota = float(input(f'Ingrese la nota del alumno {i+1}: '))
  notas.append(nota)

for i in notas:
  promedio += i

  if i > nota_mayor:
    nota_mayor = i  
  if i < nota_menor or nota_menor == 0:
    nota_menor = i

  print(f'La nota del alumno {notas.index(i)+1} es: {i}')

promedio /= len(notas)
print(f'El promedio es: {promedio}')
print(f'La nota mayor es: {nota_mayor}')
print(f'La nota menor es: {nota_menor}')

# Ejercicio 2
productos = []

for i in range(2):
  productos.append(input(f'Ingrese el producto {i+1}: '))

productos_ordenados = sorted(productos)

for i in productos_ordenados:
  print(i, end = ' ')

print()
eliminar = input('Desea eliminar un elemento? (s/n): ')

if eliminar == 's':
  eliminar_producto = input('Ingrese un producto a eliminar: ')
  productos_ordenados.remove(eliminar_producto)
  for i in productos_ordenados:
    print('Lista actualizada: ', i, end = ' ')

# ejercicio 3
import random
numeros = []
for i in range(15):
  numeros.append(random.randint(1,100))

lista_pares = []
lista_impares = []

for i in numeros:
  if i % 2 == 0:
    lista_pares.append(i)
  else:
    lista_impares.append(i)

print(f'la lista de numeros pares tiene {len(lista_pares)} numeros ')
print(f'la lista de numeros impares tiene {len(lista_impares)} numeros ')

print(f'la lista de numeros pares: ')
for i in lista_pares:
  print(i, end=' ')
print()  

print(f'la lista de numeros impares: ')
for i in lista_impares:
  print(i, end=' ')
print()

#ejercicio 4
datos = [1,3,5,3,7,1,9,5,3]

lista_limpia = []

for i in datos:
  if lista_limpia.count(i) == 0:
    lista_limpia.append(i)

print('La lista sin elementos repetidos es: ')
for i in lista_limpia:
  print(i, end=' ')
print()

#ejercicio 5
alumnos_presentes = input('Ingrese los 8 alumnos presentes (separados por un espacio): ')

lista_alumnos = alumnos_presentes.split()
print(lista_alumnos)

menu = input('Ingrese 1 si quiere agregar un alumno\nIngrese 2 si quiere eliminar un alumno \nIngrese cualquier numero si no quiere realizar ninguna accion\n')

while menu == '1' or menu == '2':
  if menu == '1':
    alumno = input('Ingrese el alumno a agregar: ')
    lista_alumnos.append(alumno)

    for i in lista_alumnos:
      print(i, end=' ')
    print()

    menu = input('Ingrese 1 si quiere agregar un alumno\nIngrese 2 si quiere eliminar un alumno \nIngrese cualquier numero si no quiere realizar ninguna accion\n')

  elif menu == '2':
    alumno = input('Ingrese el alumno a eliminar: ')
    lista_alumnos.remove(alumno)

    for i in lista_alumnos:
      print(i, end=' ')
    print()

    menu = input('Ingrese 1 si quiere agregar un alumno\nIngrese 2 si quiere eliminar un alumno \nIngrese cualquier numero si no quiere realizar ninguna accion\n')


#ejercicio 6
numeros = []

for i in range(7):
  numero = int(input(f'Ingrese el numero {i+1}: '))
  numeros.append(numero)

ultimo_numero = numeros.pop()
numeros.insert(0, ultimo_numero)

for i in numeros:
  print(i, end=' ') 
print() 

# ejercicio 7
matriz = [[0] * 7 for i in range(2)]
suma_max = 0
suma_min = 0
mayor_amplitud = 0
dia_mayor_amplitud = ''

etiquetas = ['minima', 'maxima']

for i in range(2):
  for j in range(7):
    matriz[i][j] = int(input(f'Ingrese la temperatura {etiquetas[i]} del dia {j+1}: '))

for i in range(7):
  suma_max += matriz[1][i]
  suma_min += matriz[0][i]

  amplitud = matriz[1][i] - matriz[0][i]

  if amplitud > mayor_amplitud:
    mayor_amplitud = amplitud
    dia_mayor_amplitud = i + 1

promedio_max = suma_max / 7
promedio_min = suma_min / 7

print(f'El promedio de las temperaturas maximas es: {promedio_max}')
print(f'El promedio de las temperaturas minimas es: {promedio_min}')
print(f'La mayor amplitud termica fue de {mayor_amplitud} grados y se dio el dia {dia_mayor_amplitud}')

# ejercicio 8
notas = [[0] * 3 for i in range(5)]
suma_notas = 0

for i in range(5):
  for j in range(3):
    notas[i][j] = float(input(f'Ingrese la nota del alumno {i+1} en la materia {j+1}: '))

for i in range(5):
  for j in range(3):
    suma_notas += notas[i][j]

  promedio = suma_notas / 3
  print(f'El promedio del alumno {i+1} es: {promedio}')
  suma_notas = 0

for j in range(3):
  suma_notas = 0
  for i in range(5):
    suma_notas += notas[i][j]

  promedio = suma_notas / 5
  print(f'El promedio de la materia {j+1} es: {promedio}')

# ejercicio 9
matriz = [['-'] * 3 for i in range(3)]

turno = True

for i in range(9):
  if turno:
    jugador = 'X'
  else:
    jugador = 'O'

  fila = int(input(f'Jugador {jugador}, ingrese la fila (0, 1 o 2): '))
  columna = int(input(f'Jugador {jugador}, ingrese la columna (0, 1 o 2): '))

  if matriz[fila][columna] == '-':
    matriz[fila][columna] = jugador
    turno = not turno
  else:
    print('Esa casilla ya está ocupada. Intente de nuevo.')

  for i in range(3):
    for j in range(3):
      print(matriz[i][j], end=' ')
    print()

# ejercicio 10
matriz = [[0] * 4 for i in range(7)]

dia_mayor_ventas = 0
ventas_max = 0

producto_mayor_ventas = 0
ventas_producto_max = 0


for i in range(7):
  for j in range(4):
    matriz[i][j] = int(input(f'Ingrese el numero de ventas del dia {i+1} del producto {j+1}: '))

for i in range(4):
  suma_ventas = 0
  for j in range(7):
    suma_ventas += matriz[j][i]
  if suma_ventas > ventas_producto_max:
    ventas_producto_max = suma_ventas
    producto_mayor_ventas = i + 1

  print(f'El total de ventas del producto {i+1} es: {suma_ventas}')

for i in range(7):
  suma_ventas = 0
  for j in range(4):
    suma_ventas += matriz[i][j]
  
  if suma_ventas > ventas_max:
    ventas_max = suma_ventas
    dia_mayor_ventas = i + 1

print(f'El dia con mayor venta fue el {dia_mayor_ventas} con un total de {ventas_max} unidades vendidas.')  
print(f'El producto con mayor venta fue el {producto_mayor_ventas} con un total de {ventas_producto_max} unidades vendidas.')  

# ejercicio 11
alumnos = []

for i in range(10):
  alumnos.append(input(f'Ingrese el nombre del alumno {i+1}: '))

alumno_buscado = input('Ingrese el nombre del alumno a buscar: ')
if alumno_buscado in alumnos:
  print(f'El alumno {alumno_buscado} se encuentra en la lista. \nEn la posicion {alumnos.index(alumno_buscado)+1} de la lista.')
else:
  print(f'El alumno {alumno_buscado} no se encuentra en la lista.')

# ejercicio 12
numeros = []
for i in range(8):
  numeros.append(int(input(f'Ingrese el numero {i+1}: ')))

numeros_menor_mayor = sorted(numeros)
numeros_mayor_menor = sorted(numeros, reverse=True)

print('Los numeros ordenados de menor a mayor son: ')
for i in numeros_menor_mayor:
  print(i, end=' ')
print()

print('Los numeros ordenados de mayor a menor son: ')
for i in numeros_mayor_menor: 
  print(i, end=' ') 
print()

# ejercicio 13
puntajes = [450, 1200, 875, 990, 300, 1500, 640]  

puntajes_ordenados = sorted(puntajes, reverse=True)

print(f'El puntaje mas bajo es: {puntajes_ordenados[-1]}')
print(f'El puntaje mas alto es: {puntajes_ordenados[0]}')

print('El ranking de puntajes de mayor a menor es: ')
for i in puntajes_ordenados:
  print(i, end=' ')
print()

print('El puntaje 990 se encuentra en la posicion:', puntajes_ordenados.index(990) + 1)