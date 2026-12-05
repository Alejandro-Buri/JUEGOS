import random

from colores import color, texto 
from animacion import (
    limpiar_pantalla, pausar_continuar, mostrar_titulo,
    abrir_cofre, animar_entrenamiento, animar_mision,
    animar_combate, animar_compra, animar_nivel, mostrar_derrota
)
from personaje import (dibujar_personaje, animar_equipar,
                       mostrar_eleccion_genero)


class GestorAventura:

    def __init__(self):
        print("hola")