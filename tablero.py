jugador_1 = "juan "
jugador_2 = "owwn "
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

accion_del_jugador_1 = int(input(jugador_1 +"ingresa la columna en la que quieres poner una x: "))

accion_del_jugador_2 = int(input(jugador_2+"ingresa la columna en la que quieres poner un O: "))
if accion_del_jugador_1 == accion_del_jugador_2:

    print("|"+casilla1+"|"+casilla2+"|"+casilla3+"|"+casilla4+"|")
    print("|"+casilla5+"|"+casilla6+"|"+casilla7 +"|"+ casilla8+"|")
    print("|"+casilla9+"|"+casilla10+"|"+casilla11 +"|"+ casilla12+"|")
    print("|"+casilla13+"|"+casilla14+"|"+casilla15 +"|"+ casilla16+"|")
else:
    print ("intenta de nuevo")
    