# Ejercicio 1: ¿Es par o impar?
# Cambia el valor de 'numero' para probar con un par (ej. 8) y un impar (ej. 7)
numero = 8
es_par = numero % 2 == 0
print("Ejercicio 1 -> numero:", numero, "| es_par:", es_par)


# Ejercicio 2: Concatenar vs. sumar
texto_a = "5"
texto_b = "3"

# Al usar + con cadenas (str), Python las une una tras otra (concatena)
suma_texto = texto_a + texto_b
# Al convertir con int(), Python realiza una suma aritmética real
suma_numerica = int(texto_a) + int(texto_b)

print("Ejercicio 2 -> Concatenación:", suma_texto)
print("Ejercicio 2 -> Suma numérica:", suma_numerica)


# Ejercicio 3: Mini reporte de un perfil
nombre = "Valeria"
edad = 20
estatura = 1.65
es_estudiante = True

print("Ejercicio 3 -> nombre:", nombre, "| tipo:", type(nombre))
print("Ejercicio 3 -> edad:", edad, "| tipo:", type(edad))
print("Ejercicio 3 -> estatura:", estatura, "| tipo:", type(estatura))
print("Ejercicio 3 -> es_estudiante:", es_estudiante, "| tipo:", type(es_estudiante))

# Extra: combinar datos en un mensaje usando str()
mensaje_perfil = nombre + " tiene " + str(edad) + " años."
print("Ejercicio 3 (Extra) ->", mensaje_perfil)


# Ejercicio 4: Operadores aritméticos básicos
# Prueba cambiando estos valores (por ejemplo, a 17 y 5 para enlazar con el Ejercicio 5)
a = 17
b = 5

print("Ejercicio 4 -> Suma (+):", a + b)
print("Ejercicio 4 -> Resta (-):", a - b)
print("Ejercicio 4 -> Multiplicación (*):", a * b)
print("Ejercicio 4 -> División (/):", a / b)


# Ejercicio 5: División entera y módulo
# Usamos las mismas variables 'a' y 'b' del ejercicio anterior (17 y 5)
division_entera = a // b
residuo = a % b

print("Ejercicio 5 -> División entera (//):", division_entera)
print("Ejercicio 5 -> Residuo (%):", residuo)

# Diferencia entre / y //:
# '/' devuelve una división decimal exacta de tipo float (ej. 17 / 5 = 3.4).
# '//' trunca/redondea hacia abajo al entero más cercano (ej. 17 // 5 = 3).


# Ejercicio 6: Operadores relacionales
# Prueba primero con números distintos y luego con iguales (ej. x = 10, y = 10)
x = 10
y = 14

mayor_que = x > y
menor_que = x < y
igual_que = x == y
diferente_de = x != y

print("Ejercicio 6 -> x > y:", mayor_que)
print("Ejercicio 6 -> x < y:", menor_que)
print("Ejercicio 6 -> x == y:", igual_que)
print("Ejercicio 6 -> x != y:", diferente_de)


# Ejercicio 7: Operadores lógicos
# Expresiones basadas en comparaciones (no valores booleanos sueltos)
comp_1 = 12 > 5      # True
comp_2 = 8 == 10     # False

comb_and = comp_1 and comp_2
comb_or = comp_1 or comp_2
comb_not = not comp_2

print("Ejercicio 7 -> comp_1 and comp_2:", comb_and)
print("Ejercicio 7 -> comp_1 or comp_2:", comb_or)
print("Ejercicio 7 -> not comp_2:", comb_not)


# Ejercicio 8: Promedio y aprobación
# Cambia calif_1, calif_2 y calif_3 para probar un caso True y otro False
calif_1 = 8.5
calif_2 = 7.0
calif_3 = 9.0

promedio = (calif_1 + calif_2 + calif_3) / 3
aprobado = promedio >= 6

print("Ejercicio 8 -> promedio:", promedio)
print("Ejercicio 8 -> aprobado:", aprobado)


# Ejercicio 9: Validación de elegibilidad
# Caso 1 (elegible con 'and'): edad = 21, nacionalidad = "mexicana" -> True
# Caso 2 (no elegible con 'and'): edad = 16, nacionalidad = "mexicana" -> False
# Caso 3 (no elegible con 'and'): edad = 22, nacionalidad = "argentina" -> False
edad_persona = 21
nacionalidad = "mexicana"

es_elegible = (edad_persona > 17) and (nacionalidad == "mexicana")
print("Ejercicio 9 -> es_elegible (and):", es_elegible)

# Extra: comparación usando 'or'
es_elegible_or = (edad_persona > 17) or (nacionalidad == "mexicana")
print("Ejercicio 9 (Extra) -> es_elegible_or (or):", es_elegible_or)

# Con 'and', se requiere que AMBAS condiciones sean verdaderas (edad > 17 y nacionalidad == "mexicana").
# Con 'or', basta con que UNA sola de las dos condiciones sea verdadera (por ejemplo, alguien menor de 18
# pero con nacionalidad "mexicana" daría True con 'or', mientras que con 'and' daría False).