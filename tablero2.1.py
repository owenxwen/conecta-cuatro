print("Bienvenido a nuestro increible y divertidisimo juego super innovador")
print("Por favor jugadores, a continuacion ingresen sus nombres")

jugador_1 = str(input("jugador 1:"))
#Se verifica que los nombres ingresados sean validos 
while jugador_1 == "":
    print("ERROR, el jugador 1 no ingreso un nombre valido, por favor intente de nuevo")
    jugador_1 = str(input())

    
jugador_2 = str(input("jugador 2:"))
while jugador_2 == "":
    print("ERROR, el jugador 2 no ingreso un nombre valido, por favor intente de nuevo")
    jugador_2 = str(input())

print("Por favor, a continuacion, ingresen el numero de filas que conformarán el tablero de juego")

filas = int(input("filas:"))
while filas < 3 or filas== None :
    print("ERROR, el numero de filas debe ser mayor que 3, intentelo de nuevo")
    filas = int(input())

print("Por favor, a continuacion, ingresen el numero de columnas que conformarán el tablero de juego")

columnas = int(input("columnas:"))
while columnas < 3 or columnas == None :
    print("ERROR, el numero de columnas debe ser mayor que 3, intentelo de nuevo")
    columnas = int(input())
print ("¡El juego ha comenzado!")

casilla1 = "-"
casilla2 = "-"
casilla3 = "-"
casilla4 = "-"
casilla5 = "-"
casilla6 = "-"
casilla7 = "-"
casilla8 = "-"
casilla9 = "-"
casilla10 = "-"
casilla11 = "-"
casilla12 = "-"
casilla13 = "-"
casilla14 = "-"
casilla15 = "-"
casilla16 = "-"

# Se crea una funcion donde se define que el tablero de juego cambiara segun los movimientos de los jugadores

def imprimir_tablero():
    print(" 1 2 3 4")
    print("+-------+")
    print("|"+casilla1+"|"+casilla2+"|"+casilla3+"|"+casilla4+"|")
    print("|"+casilla5+"|"+casilla6+"|"+casilla7+"|"+casilla8+"|")
    print("|"+casilla9+"|"+casilla10+"|"+casilla11+"|"+casilla12+"|")
    print("|"+casilla13+"|"+casilla14+"|"+casilla15+"|"+casilla16+"|")
    print("+-------+")

# Se crea una funcion que verifica si hay un ganador

def verificar_ganador():
    
    # Filas
    if casilla1 == casilla2 == casilla3 == casilla4 != "-": return True
    if casilla5 == casilla6 == casilla7 == casilla8 != "-": return True
    if casilla9 == casilla10 == casilla11 == casilla12 != "-": return True
    if casilla13 == casilla14 == casilla15 == casilla16 != "-": return True
    
    # Columnas
    if casilla1 == casilla5 == casilla9 == casilla13 != "-": return True
    if casilla2 == casilla6 == casilla10 == casilla14 != "-": return True
    if casilla3 == casilla7 == casilla11 == casilla15 != "-": return True
    if casilla4 == casilla8 == casilla12 == casilla16 != "-": return True
    
    # Diagonales
    if casilla1 == casilla6 == casilla11 == casilla16 != "-": return True
    if casilla4 == casilla7 == casilla10 == casilla13 != "-": return True
    
    return False

# Empieza el primer turno del juego, se muestra la funcion definida como tablero de juego

imprimir_tablero()

# Se define una variable como el primer turno del primer jugador

mov1 = int(input(jugador_1 + " elige la columna donde quieres que caiga tu ficha(1-4): "))
while mov1 < 1 or mov1 > 4:
    print (f"{mov1} no es un valor valido, intente con un valor entre 1 y 4")
    mov1 = int(input(jugador_1 + " elige la columna donde quieres que caiga tu ficha(1-4): "))

#modifica la variable elegida por el jugador
if mov1 == 1 and casilla13 == "-": casilla13 = "X"
if mov1 == 2 and casilla14 == "-": casilla14 = "X"
if mov1 == 3 and casilla15 == "-": casilla15 = "X"
if mov1 == 4 and casilla16 == "-": casilla16 = "X"

if verificar_ganador():
    print(jugador_1 + " gana!")
else:
    
    imprimir_tablero()
    mov2 = int(input(jugador_2 + " elige la columna en donde quieres que caiga tu (1-4): "))
    #verifica si los datos ingresados siguen las metricas
    while mov2 < 1 or mov2 > 4:
        print (f"{mov2} no es un valor valido, intente con un valor entre 1 y 4")
        mov2 = int(input(jugador_1 + " elige la columna donde quieres que caiga tu ficha(1-4): "))
    #Pone el simbolo del segundo jugador encima de el otro jugador
    if mov2==mov1:
        if mov2 == 1 and casilla9 == "-": casilla9 = "O"
        if mov2 == 2 and casilla10 == "-": casilla10 = "O"
        if mov2 == 3 and casilla11 == "-": casilla11 = "O"
        if mov2 == 4 and casilla12 == "-": casilla12 = "O"
    else:
        print("sigan jugando, faltan turnos")
        
    if mov2 == 1 and casilla13 == "-": casilla13 = "O"
    if mov2 == 2 and casilla14 == "-": casilla14 = "O"
    if mov2 == 3 and casilla15 == "-": casilla15 = "O"
    if mov2 == 4 and casilla16 == "-": casilla16 = "O"
            
    imprimir_tablero()
    
    #verifica si hay un jugador (es un ensayo)
    if verificar_ganador():
        print(jugador_2 + " gana!")
    else:
        print("Sigan jugando (faltan turnos...)")