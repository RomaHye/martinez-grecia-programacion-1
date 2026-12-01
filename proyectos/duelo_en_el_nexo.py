"""
Nombre del juego: Duelo en el Nexo Creativo
Integrantes: [Grecia Guadalupe Martinez Acosta], [Damian Emiliano Lozano Pozos]
Fecha: 24 de noviembre de 2026
Materia: Programacion I (V2213) - Licenciatura en Creatividad Digital (CUGDL)
"""

import random


def mostrar_introduccion():
    """Muestra la historia, el tablero tactico y las reglas de la batalla."""
    print("\n" + "=" * 62)
    print("           DUELO EN EL NEXO CREATIVO")
    print("=" * 62)
    print(
        "Historia: En el Nexo Creativo del CUGDL, un Glitch Soberano\n"
        "intenta corromper los proyectos digitales. Toma posiciones en el\n"
        "tablero 3x3, gestiona tu energia y usa tus ataques para derrotarlo."
    )
    print("\nReglas:")
    print("  - Empiezas con 100 HP, 60 de Energia y 0 puntos.")
    print("  - El rival inicia con 110 HP.")
    print("  - En cada turno puedes atacar, moverte en el tablero o usar objeto.")
    print("  - Estar en la misma fila o columna que el rival aumenta tu dano y tu probabilidad de critico.")
    print("  - Si no tienes energia suficiente para un ataque, elige otro (Chispa de Respaldo no cuesta energia).")
    print("  - Ganas si reduces el HP del rival a 0 o menos con HP > 0.")
    print("  - Pierdes si tu HP llega a 0 o si agotas los 15 turnos.")
    print("=" * 62)


def crear_tablero_batalla():
    """Crea y devuelve una matriz 3x3 que representa la arena de combate."""
    arena = []
    for _ in range(3):
        fila = ["." for _ in range(3)]
        arena.append(fila)
    return arena


def mostrar_arena(arena, j_fila, j_col, e_fila, e_col):
    """Actualiza la matriz con las posiciones actuales y la imprime."""
    # Paso 1: limpiar la arena
    for i in range(len(arena)):
        for j in range(len(arena[i])):
            arena[i][j] = "."

    # Paso 2: colocar al enemigo y al jugador
    arena[e_fila][e_col] = "E"
    arena[j_fila][j_col] = "J"
    if j_fila == e_fila and j_col == e_col:
        arena[j_fila][j_col] = "J/E"

    # Paso 3: imprimir la matriz
    print("\n--- ARENA TACTICA (3x3) ---")
    for i in range(len(arena)):
        linea = ""
        for j in range(len(arena[i])):
            linea += f"[{arena[i][j]:^3}] "
        print(linea)
    print("Leyenda: J=Jugador | E=Glitch Soberano | J/E=Cuerpo a cuerpo | .=Zona")


def leer_numero_en_rango(minimo, maximo, mensaje):
    """Valida que la entrada no este vacia, sea numero entero y este en rango."""
    while True:
        texto = input(mensaje).strip()
        if texto == "":
            print("Error: la entrada no puede estar vacia.")
            continue
        # isdecimal() asegura que solo haya digitos (rechaza letras, signos y simbolos raros)
        if not texto.isdecimal():
            print("Error: ingresa un numero entero valido.")
            continue
        valor = int(texto)
        if valor < minimo or valor > maximo:
            print(f"Error: elige un numero entre {minimo} y {maximo}.")
            continue
        return valor


def calcular_dano(dano_base, alineado, es_critico):
    """Calcula el dano final de un ataque aplicando bonificacion y critico."""
    dano_total = dano_base
    if alineado:
        dano_total += 8
    if es_critico:
        dano_total = int(dano_total * 1.5)
    return dano_total


def turno_jugador(hp_jugador, energia, hp_enemigo, puntaje, j_fila, j_col, e_fila, e_col, ataques, pociones):
    """Ejecuta el turno del jugador y devuelve los estados actualizados."""
    print("\n--- TU TURNO ---")
    print(f"1. Atacar [Energia: {energia}]")
    print("2. Moverse en la arena (1 = Arriba, 2 = Abajo, 3 = Izquierda, 4 = Derecha)")
    print(f"3. Usar Parche de Codigo (+30 HP) [Disponibles: {pociones}]")

    accion = leer_numero_en_rango(1, 3, "Selecciona tu accion (1-3): ")

    if accion == 1:
        print("\nAtaques disponibles:")
        for idx, ataque in enumerate(ataques, start=1):
            print(f"  {idx}. {ataque[0]} ({ataque[1]} dano, {ataque[2]} energia)")

        # Se repite la pregunta hasta que elija un ataque que si pueda pagar
        while True:
            elegido = leer_numero_en_rango(1, len(ataques), "Elige un ataque: ")
            # El dano y el costo se leen de la lista de ataques (nombre, dano, energia)
            dano_base = ataques[elegido - 1][1]
            costo_energia = ataques[elegido - 1][2]
            if energia >= costo_energia:
                break
            print("No tienes suficiente energia para ese ataque. Elige otro.")

        energia -= costo_energia
        # Estar alineado = misma fila o misma columna que el rival
        alineado = (j_fila == e_fila) or (j_col == e_col)
        # Alineado, el critico es mas probable (45%); si no, solo 20%
        prob_critico = 45 if alineado else 20
        # Se tira un numero del 1 al 100; es critico si cae dentro de la probabilidad
        es_critico = random.randint(1, 100) <= prob_critico

        dano = calcular_dano(dano_base, alineado, es_critico)
        hp_enemigo -= dano
        puntaje += dano * 2
        if es_critico:
            puntaje += 15

        tipo_golpe = "GOLPE CRITICO" if es_critico else "Ataque acertado"
        print(f"{tipo_golpe}: causaste {dano} de dano al Glitch Soberano.")

    elif accion == 2:
        direccion = leer_numero_en_rango(1, 4, "Direccion (1=Arriba, 2=Abajo, 3=Izq, 4=Der): ")
        nueva_f, nueva_c = j_fila, j_col

        if direccion == 1:
            nueva_f -= 1
        elif direccion == 2:
            nueva_f += 1
        elif direccion == 3:
            nueva_c -= 1
        elif direccion == 4:
            nueva_c += 1

        # Revisa que la nueva posicion no se salga del tablero 3x3
        if (nueva_f < 0 or nueva_f >= 3) or (nueva_c < 0 or nueva_c >= 3):
            print("¡Borde del Nexo! No pudiste avanzar en esa direccion.")
        else:
            j_fila, j_col = nueva_f, nueva_c
            energia = min(60, energia + 12)
            puntaje += 5
            print("Te reposicionaste en la arena y recuperaste +12 de energia.")

    else:
        if pociones > 0 and hp_jugador < 100:
            hp_jugador = min(100, hp_jugador + 30)
            pociones -= 1
            puntaje += 10
            print("Aplicaste un Parche de Codigo y recuperaste +30 HP.")
        elif pociones <= 0:
            print("No te quedan Parches de Codigo. Pierdes el turno.")
        else:
            print("Tu HP ya esta al maximo (100). Pierdes el turno.")

    return hp_jugador, energia, hp_enemigo, puntaje, j_fila, j_col, pociones


def jugar_batalla(nombre):
    """Gestiona el ciclo principal de la batalla y devuelve (gano, puntaje_final)."""
    arena = crear_tablero_batalla()
    hp_jugador = 100
    energia = 60
    hp_enemigo = 110
    puntaje = 0
    turnos_restantes = 15
    pociones = 2

    j_fila, j_col = 2, 0
    e_fila, e_col = 0, 2

    # Cada ataque es una lista: [nombre, dano, costo de energia]
    ataques = [
        ["Pulso Vectorial", 18, 10],
        ["Renderizado Critico", 30, 22],
        ["Chispa de Respaldo", 12, 0],
    ]

    # La batalla sigue mientras ambos tengan vida y queden turnos
    while hp_jugador > 0 and hp_enemigo > 0 and turnos_restantes > 0:
        mostrar_arena(arena, j_fila, j_col, e_fila, e_col)
        print(
            f"Turno: {16 - turnos_restantes} (Restan {turnos_restantes}) | "
            f"Tu HP: {hp_jugador} | Energia: {energia} | "
            f"Rival HP: {max(0, hp_enemigo)} | Puntos: {puntaje}"
        )

        hp_jugador, energia, hp_enemigo, puntaje, j_fila, j_col, pociones = turno_jugador(
            hp_jugador, energia, hp_enemigo, puntaje, j_fila, j_col, e_fila, e_col, ataques, pociones
        )

        # Si el rival ya no tiene vida, termina la batalla sin que el enemigo juegue
        if hp_enemigo <= 0:
            break

        # Turno del enemigo
        print("\n--- TURNO DEL GLITCH SOBERANO ---")
        # El enemigo elige al azar entre atacar o moverse
        mov_enemigo = random.choice(["atacar", "mover"])
        if mov_enemigo == "mover":
            e_fila = random.randint(0, 2)
            e_col = random.randint(0, 2)
            print("El Glitch Soberano cambio de posicion en la arena.")
        else:
            dano_enemigo = random.randint(12, 22)
            if j_fila == e_fila and j_col == e_col:
                dano_enemigo += 5
            hp_jugador = max(0, hp_jugador - dano_enemigo)
            print(f"El Glitch Soberano te ataco y te quito {dano_enemigo} HP.")

        # Al final de cada ronda se recupera un poco de energia y se gasta un turno
        energia = min(60, energia + 6)
        turnos_restantes -= 1

    print("\n=== RESULTADO DE LA BATALLA ===")
    # Gana solo si el rival llego a 0 HP y el jugador sigue vivo
    if hp_enemigo <= 0 and hp_jugador > 0:
        # Bono de puntos por cada turno que sobro
        bono = turnos_restantes * 10
        puntaje += bono
        print(f"¡Victoria, {nombre}! Derrotaste al Glitch Soberano (+{bono} pts por turnos restantes).")
        return True, puntaje

    if hp_jugador <= 0:
        print(f"Derrota, {nombre}: tu sistema llego a 0 HP.")
    else:
        print(f"Derrota, {nombre}: se agotaron los 15 turnos antes de derrotar al rival.")
    return False, puntaje


def main():
    """Funcion principal que controla la repeticion del juego."""
    # Se pide el nombre una sola vez y se pasa a la batalla como parametro
    nombre = input("Nombre del jugador: ").strip()
    if nombre == "":
        nombre = "Jugador"
    mostrar_introduccion()
    jugar_de_nuevo = True

    while jugar_de_nuevo:
        gano, puntaje_final = jugar_batalla(nombre)
        estado = "GANASTE" if gano else "PERDISTE"
        print(f"Estado final: {estado} | Puntaje total: {puntaje_final}")

        opcion = leer_numero_en_rango(1, 2, "¿Quieres jugar otra batalla? (1 = Si, 2 = No): ")
        if opcion == 2:
            jugar_de_nuevo = False
            print("¡Hasta la proxima batalla en el Nexo Creativo!")


if __name__ == "__main__":
    main()