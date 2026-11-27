# Conté les funcions dels dos jocs de l'Arcade.
import random
import robot


# Gestiona les rondes i puntuacions de pedra paper tisora.
def janken():
    print("\n--- PEDRA, PAPER, TISORA ---")
    print("1. El primer que arribi a 3 victòries")
    print("2. Al millor de 5 rondes")

    while True:
        mode = input("Tria el mode de partida: ").strip()

        if mode in ("1", "2"):
            break

        print("Mode incorrecte. Tria 1 o 2.")

    maquina = robot.robot()
    punts_jugador = 0
    punts_robot = 0
    rondes = 0

    while True:
        jugada = input("Pedra, paper o tisora? ").strip().lower()

        if jugada not in ("pedra", "paper", "tisora"):
            print("Jugada incorrecta. Torna-ho a intentar.")
            continue

        jugada_robot = maquina.playing()
        rondes += 1

        print("El robot ha triat:", jugada_robot)

        if jugada == jugada_robot:
            print("Empat!")
        elif (
            (jugada == "pedra" and jugada_robot == "tisora")
            or (jugada == "paper" and jugada_robot == "pedra")
            or (jugada == "tisora" and jugada_robot == "paper")
        ):
            punts_jugador += 1
            print("Has guanyat la ronda!")
        else:
            punts_robot += 1
            print("El robot guanya la ronda.")

        print("Ronda:", rondes)
        print(f"Tu: {punts_jugador} | Robot: {punts_robot}")

        if mode == "1" and (punts_jugador == 3 or punts_robot == 3):
            break

        if mode == "2" and rondes == 5:
            break

    if punts_jugador > punts_robot:
        print("Has guanyat la partida!")
    elif punts_robot > punts_jugador:
        print("El robot guanya la partida...")
    else:
        print("La partida ha acabat en empat!")


# Genera un número secret i compta els intents vàlids.
def nana():
    print("\n--- ENDEVINAR EL NÚMERO ---")
    print("Endevina un número entre 1 i 100.")

    secret = random.randint(1, 100)
    intents = 0

    while True:
        entrada = input("Introdueix un número: ").strip()

        if len(entrada) > 3 or not entrada.isascii() or not entrada.isdecimal():
            print("Introdueix un número enter entre 1 i 100.")
            continue

        numero = int(entrada)

        if not 1 <= numero <= 100:
            print("El número ha d'estar entre 1 i 100.")
            continue

        intents += 1

        if numero > secret:
            print("Massa alt")
        elif numero < secret:
            print("Massa baix")
        else:
            print("Felicitats! Has endevinat el número!")
            print("Nombre d'intents:", intents)
            break