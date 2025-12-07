# 1.Uso básico de While
print("\n\nEjercicio 1: Uso básico de While\n")
ej1_numero = 1
while ej1_numero < 6:
    print(ej1_numero)
    ej1_numero = ej1_numero + 1
#Comentario: El ciclo recorre los numeros y luego finaliza cuando la afirmación de que el número es menor a 6 deja de cumplirse.

# 2.Uso basico de For
print("\n\nEjercicio 2: Uso basico de For\n")
frutas = ["manzana", "plátano", "naranja"]
for fruta in frutas:
    print(fruta)
#Comentario: El ciclo recorre la lista de frutas y finaliza al terminar de recorrerlas

# 3.Condición de un ciclo
print("\n\nEjercicio 3: Condición de un ciclo\n")
for numero in range(1,11):
    if numero % 2 == 0:
        print(f"{numero}: Par")
    else:
        print(f"{numero}: Impar")
#Comentario: El ciclo recorre los numeros del 1 al 10 y finaliza al llegar al 10, inclueyendo a este último

# 4.Ciclo infinito controlado por break
print("\n\nEjercicio 4: Ciclo infinito controlado por break\n")
while True:
    numero_ciclo_infinito = int(input("Ingresa un número: "))
    if numero_ciclo_infinito == 0:
        break
    else:
        print(f"El número ingresado es {numero_ciclo_infinito}")
        print("Si quieres finalizar el ciclo, escribe 0")
#Comentario: El ciclo repite una condicional de forma indefinida y finaliza cuando se ingresa un 0 ejecutando un break.

# 5.Ciclo anidado
print("\n\nEjercicio 5: Ciclo anidado\n")
for n1 in range(1, 4):
    print(f"*Tabla del {n1}:")
    for n2 in range(1,11):
        print(f"{n1} x {n2} = {n1*n2}")
#Comentario: El ciclo recorre los números del 1 al 3, y dentro de cada número, recore a su vez los numeros del 1 al 10. Luego de completar este ciclo, este finaliza.

# 6.Uso de continue
print("\n\nEjercicio 6: Uso de continue\n")
lista_nombres = ["Pedro", "Juan", "Diego"]
for nombre in lista_nombres:
    if nombre == "Juan":
        continue
    print(nombre)
#Comentario: El ciclo recorre una lista de nombres y finaliza al terminar de recorrer la lista.
