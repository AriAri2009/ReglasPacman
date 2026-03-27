#-------------Reglas de PacMan--------------------
#Funciones Booleanas:
#Tarea 1.- Definir si Pac-Man se come un fantasma (La función debería volver True solo si Pac-Man tiene una pastilla de energía activa y está tocando un fantasma)
def eat_ghost(power_pill , touching_ghost):
    return power_pill and touching_ghost

#Tarea 2.- Definir si Pac-Man anota puntos (La función debería volver True, si Pac-Man está tocando una bolita de energía o un punto.)
def score(power_ball, touching_point):
     return power_ball or touching_point

#Tarea 3.- Definir si Pac-Man pierde (La función debería volver True, si Pac-Man está tocando un fantasma y no tiene una pastilla de energía activa.)
def lose(touching_ghost, power_pill ):
     return touching_ghost and not power_pill

#Tarea 4.- Definir si Pac-Man gana (La función debería regresar True, si Pac-Man se ha comido todos los puntos y no ha perdido según los parámetros definidos en la parte 3.)
def win(eating_points, touching_ghost , power_pill,):
     return eating_points and not lose(power_pill,touching_ghost) 
 
 #Ejecucion de las funciones
 #Las que son verdaderas:
 
print("------------En este casos, las funciones son verdaderas--------------------")
print("¿Pac-man puede comerse a un fantasma?:", eat_ghost(True,True))
print("¿Pac-man anotó puntos?:", score(False,True))
print("¿Pac-man perdío?:", lose(True,False))
print("¿Pac-man ganó?:", win(True,True, False), win(True,True, True))

#Las que son falsas

print("------------En este casos, las funciones son falsas--------------------")
print("¿Pac-man puede comerse a un fantasma?:",eat_ghost(False, False))
print("¿Pac-man anotó puntos?:", score(False,False))
print("¿Pac-man perdío?:", lose(False,True))
print("¿Pac-man ganó?:", win(False,True, False), win(True,False, True) )