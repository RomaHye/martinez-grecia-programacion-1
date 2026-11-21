# Ejercicio 1: Clasificación por edad

edad = int(input("Ingresa tu edad: "))

if edad < 13:
    print("Niño")
elif edad <= 17:
    print("Adolescente")
else:
    print("Adulto")


# Ejercicio 2: Validar acceso (usuario y contraseña)

usuario_correcto = "admin"
contrasena_correcta = "1234"

usuario = input("Ingresa tu usuario: ")
contrasena = input("Ingresa tu contraseña: ")

if usuario == usuario_correcto and contrasena == contrasena_correcta:
    print("Acceso concedido")
elif usuario == usuario_correcto:
    print("Contraseña incorrecta")
else:
    print("Usuario no encontrado")


# Ejercicio 3: Calculadora de envío

peso = float(input("Ingresa el peso del paquete en kg: "))

if peso <= 1:
    costo = 50
elif peso <= 5:
    costo = 90
else:
    costo = 150

if peso > 10:
    costo = costo * 0.90

print("El costo de envío es: $", costo)


# Ejercicio 4: Clasificar la temperatura

temperatura = float(input("Ingresa la temperatura: "))

if temperatura < 10:
    print("Frío")
elif temperatura <= 24:
    print("Templado")
else:
    print("Calor")


# Ejercicio 5: Calificación con letras

calificacion = float(input("Ingresa tu calificación de 0 a 100: "))

if calificacion >= 90:
    print("Calificación: A")
elif calificacion >= 80:
    print("Calificación: B")
elif calificacion >= 70:
    print("Calificación: C")
elif calificacion >= 60:
    print("Calificación: D")
else:
    print("Calificación: F")


# Ejercicio 6: Descuento por monto de compra

compra = float(input("Ingresa el monto de la compra: "))

if compra > 500:
    descuento = 20
elif compra > 200:
    descuento = 10
else:
    descuento = 0

monto_descuento = compra * descuento / 100
total = compra - monto_descuento

print("Descuento:", descuento, "%")
print("Monto final a pagar: $", total)


# Ejercicio 7: Validar un rango con comparación encadenada

numero = float(input("Ingresa un número: "))

if 1 <= numero <= 100:
    print("El número está en el rango")
else:
    print("El número no está en el rango")


# Ejercicio 8: Clasificar el IMC

peso = float(input("Ingresa tu peso en kg: "))
estatura = float(input("Ingresa tu estatura en metros: "))

imc = peso / estatura ** 2

print("Tu IMC es:", imc)

if imc < 18.5:
    print("Bajo peso")
elif imc < 25:
    print("Normal")
elif imc < 30:
    print("Sobrepeso")
else:
    print("Obesidad")


# Ejercicio 9: Tarifas de electricidad

consumo = float(input("Ingresa el consumo mensual en kWh: "))

if consumo <= 150:
    costo = consumo * 1.20
elif consumo <= 300:
    costo = (150 * 1.20) + ((consumo - 150) * 1.80)
else:
    costo = (150 * 1.20) + (150 * 1.80) + ((consumo - 300) * 2.50)

print("Consumo:", consumo, "kWh")
print("Costo total: $", costo)
