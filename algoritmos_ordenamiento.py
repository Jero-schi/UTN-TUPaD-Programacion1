lista = [5,3,8,2]

def bubble_sort(list):
  n = len(list)
  for i in range(n):
    intercambio = False

    for j in range(0, n-i-1):
      if list[j] > list[j+1]:
        list[j], list[j+1] = list[j+1], list[j]
        intercambio = True

    if not intercambio:
      break

def selection_sort(list):
  print(list)
  n = len(list)
  for i in range(n):
    min_index = i

    for j in range(i+1, n):
      if list[j] < list[min_index]:
        min_index = j

    if min_index != i:
      list[i], list[min_index] = list[min_index], list[i]
      print(list)

def insertion_sort(list):
  n = len(list)
  for i in range(1, n):
    key = list[i]
    j = i - 1

    while j >= 0 and list[j] > key:
      list[j + 1] = list[j]
      j -= 1

    list[j + 1] = key

def merge_sort(list):
  if len(list) <= 1:
    return list

  medio = len(list) // 2
  izquierda = merge_sort(list[:medio])
  derecha = merge_sort(list[medio:])
  return merge(izquierda, derecha)

def merge(left, right):
  merged = []
  i, j = 0, 0

  while i < len(left) and j < len(right):
    if left[i] < right[j]:
      merged.append(left[i])
      i += 1
    else:
      merged.append(right[j])
      j += 1

  merged.extend(left[i:])
  merged.extend(right[j:])
  return merged

def quick_sort(lista):
  if len(lista) <= 1:
    return lista
  
  pivote = lista[-1]
  menores = []
  mayores = []

  for item in lista[:-1]:
    if item < pivote:
      menores[i] = item
    else:
      mayores[j] = item

  return quick_sort(menores) + [pivote] + quick_sort(mayores)

insertion_sort(lista)
# print(lista)