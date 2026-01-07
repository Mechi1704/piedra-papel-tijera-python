nombre1 = input("¿Como se llamará el jugador 1?: ")
nombre2 = input("¿Como se llamará el jugador 2?: ")

victJug1 = 0
victJug2 = 0

while victJug1 < 2 and victJug2 < 2:
    jugador1 = input(nombre1 + "! ¿Qué eliges? ¿Piedra, papel o tijera?: ").lower()
    jugador2 = input(nombre2 + "! ¿Qué eliges? ¿Piedra, papel o tijera?: ").lower()

    condicion1 = jugador1 == "papel" and jugador2 == "piedra"
    condicion2 = jugador1 == "piedra" and jugador2 == "tijera"
    condicion3 = jugador1 == "tijera" and jugador2 == "papel"
    if jugador1 == jugador2:
        print("Ha sido un empate")
    elif condicion1 or condicion2 or condicion3:
        print("Ha ganado: ",nombre1)
        victJug1 += 1
    else:
        print("Ha ganado: ", nombre2)
        victJug2 += 1
    
if victJug1 > victJug2:
    print (nombre1 +" ha ganado el juego")
else:
    print (nombre2 +" ha ganado el juego")