## Desafio (asignado por Sergie Code y agregado al código por mí):
#  Agregar ajuste de .strip().lower() en las entradas de rondas, movimientos y seguir_jugando;
#  Agregar la opción de jugar a mejor de 3 o 5 rondas con 'for' y 'while'; 
#  Agregar la variable de "jugador1" y "jugador2" en los movimientos con nombres propios;
#  Validar las entradas de los movimientos para que solo
#  puedan elegir entre "piedra", "papel" o "tijeras".
## Adicional por mí parte:
#  Agregar opción a bucle de 'seguir jugando' y mensaje de agradecimiento por jugar.

while True:
    print('¡Bienvenidos al juego "¿PIEDRA, PAPEL O TIJERAS?" para dos jugadores!')

    rondas = input("¿Desea jugar una partida de 1 ronda, o una a mejor de 3 o 5 rondas? (escriba '1', '3' o '5'): ").strip().lower()

    jugador1gano = 0
    jugador2gano = 0
    empate = 0

    if rondas == '1':
        rondas_a_jugar = 1

    elif rondas == '3':
        rondas_a_jugar = 3

    elif rondas == '5':
        rondas_a_jugar = 5

    rondas_validas = ['1', '3', '5']
    
    while rondas not in rondas_validas:
        print("Opción no válida. Por favor, escriba '1', '3' o '5'.")
        rondas = input("¿Desea jugar una partida de 1 ronda, o una a mejor de 3 o 5 rondas? (escriba '1', '3' o '5'): ").strip().lower()
        if rondas == '1':
            rondas_a_jugar = 1
        elif rondas == '3':
            rondas_a_jugar = 3
        elif rondas == '5':
            rondas_a_jugar = 5

    nombre1 = input("Nombre el jugador 1: ")
    nombre2 = input("Nombre el jugador 2: ")

    for i in range(rondas_a_jugar):

        movimientos_validos = ['piedra', 'papel', 'tijeras']

        jugador1 = input(nombre1+(', elige una ópcion, ¿piedra, papel o tijeras?: ')).strip().lower()

        while jugador1 not in movimientos_validos:

            print("Texto no válido. Por favor, elige entre 'piedra', 'papel' o 'tijeras'.")
            jugador1 = input(nombre1+(', elige una ópcion, ¿piedra, papel o tijeras?: ')).strip().lower()

        jugador2 = input(nombre2+(', elige una ópcion, ¿piedra, papel o tijeras?: ')).strip().lower()

        while jugador2 not in movimientos_validos:
            print("Texto no válido. Por favor, elige entre 'piedra', 'papel' o 'tijeras'.")
            jugador2 = input(nombre2+(', elige una ópcion, ¿piedra, papel o tijeras?: ')).strip().lower()

        condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
        condicion2 = jugador1 == "papel" and jugador2 == "piedra"
        condicion3 = jugador1 == "tijeras" and jugador2 == "papel"

        if jugador1 == jugador2:
            empate +=1
            print("¡La ronda ha sido un empate!")
        elif condicion1 or condicion2 or condicion3:
            jugador1gano +=1
            print("¡Ha ganado la ronda "+nombre1+"!")
        else:
            jugador2gano +=1
            print("¡Ha ganado la ronda "+nombre2+"!")
            
        if jugador1gano >= (0.5 * rondas_a_jugar):
            print("¡Felicidades "+nombre1+", has ganado la partida!")
            break
        elif jugador2gano >= (0.5 * rondas_a_jugar):
            print("¡Felicidades "+nombre2+", has ganado la partida!")
            break
        elif empate == rondas_a_jugar:
            print("¡Ha sido un empate en la partida!")
            break
        while rondas_a_jugar == 3 and (jugador1gano == 1 and jugador2gano == 1 and empate == 1):
            print("¡Ha sido un empate en la partida!")
            break
        while rondas_a_jugar == 3 and (empate == 2 and jugador1gano == 1 and jugador2gano == 0):
            print("¡Felicidades "+nombre1+", has ganado la partida!")
            break
        while rondas_a_jugar == 3 and (empate == 2 and jugador2gano == 1 and jugador1gano == 0):
            print("¡Felicidades "+nombre2+", has ganado la partida!")
            break
        while rondas_a_jugar == 5 and (jugador1gano == 2 and jugador2gano == 2 and empate == 1):
            print("¡Ha sido un empate en la partida!")
            break
        while rondas_a_jugar == 5 and (empate == 3 and jugador2gano == 1 and jugador1gano == 1):
            print("¡Ha sido un empate en la partida!")
            break
        while rondas_a_jugar == 5 and (empate == 4 and jugador1gano == 1 and jugador2gano == 0):
            print("¡Felicidades "+nombre1+", has ganado la partida!")
            break
        while rondas_a_jugar == 5 and (empate == 4 and jugador2gano == 1 and jugador1gano == 0):
            print("¡Felicidades "+nombre2+", has ganado la partida!")
            break
        while rondas_a_jugar == 5 and (jugador1gano == 2 and jugador2gano == 1 and empate == 2):
            print("¡Felicidades "+nombre1+", has ganado la partida!")
            break
        while rondas_a_jugar == 5 and (jugador2gano == 2 and jugador1gano == 1 and empate == 2):
            print("¡Felicidades "+nombre2+", has ganado la partida!")
            break
        while rondas_a_jugar == 5 and (empate == 3 and jugador1gano == 2 and jugador2gano == 0):
            print("¡Felicidades "+nombre1+", has ganado la partida!")
            break
        while rondas_a_jugar == 5 and (empate == 3 and jugador2gano == 2 and jugador1gano == 0):
            print("¡Felicidades "+nombre2+", has ganado la partida!")
            break

    print("¿Quieren seguir jugando?")
    seguir_jugando = input("SI / NO: ").strip().lower()
    if seguir_jugando == "no":
        print("¡Gracias por jugar",nombre1+" y "+nombre2+"!")
        break