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
        print("Bienvenido a la Aventura!")

    def iniciar_aventura(self):
        limpiar_pantalla()
        mostrar_titulo("Simulador RPG - Aventura por consola")
        nombre_ingreso = input(texto("Ingresa tu nombre de tu Heroe: ", color.magenta)).strip()
        if nombre_ingresado != "":
            self.nombre = nombre_ingresado
        self.elegir_genero()
        pausar_continuar("Presiona Enter para continuar tu aventura...")

        jugando = True
        while jugando:
            if self.hp <= 0:
                mostrar_derrota("self.nombre")
                jugando = False
                break
            limpiar_pantalla()
            dibujar_personaje(self.genero, self.equipo),
            self.mostrar_ficha_aventurero()
            opcion = self.mostrar_menu()

            if opcion == "1":
                self.accion_abrir_cofre()
            elif opcion == "2":
                self.accion_entrenar()
            elif opcion == "3":
                self.accion_buscar_mision()
            elif opcion == "4":
                self.accion_combate()
            elif opcion == "5":
                self.accion_comprar()
            elif opcion == "6":
                self.accion_ver_ficha()
            elif opcion == "7":
                self.accion_tomar_pocion()
            elif opcion == "0":
                limpiar_pantalla()
                print(texto("¡Gracias por jugar, (self.nombre)! .", Color.VERDE, negrita=True))
                jugando = False
            else:
                print(texto("Opción inválida. Por favor, elige una opción válida.", Color.ROJO))
                pausar_continuar()

    def mostrar_menu(self):
        print("\n¿Qué quieres hacer?")
        print("  1. Abrir Cofre")
        print("  2. Entrenar")
        print("  3. Buscar Misión")
        print("  4. Combate")
        print("  5. Ir ala Tienda")
        print("  6. Ver mi Ficha completa")
        print("  7. Tomar una Pocion")
        print("0. Salir del Juego")
        return input(texto("Elige una opción: ", Color.CIAN))
        
                
    def elegir_genero(self):
        limpiar_pantalla()
        mostrar_titulo("Elige el género de tu Héroe")
        mostrar_eleccion_genero()
        opcion_genero = input(texto("Escribe 1 o 2: ", Color.MAGENTA))
        if opcion == "1":
            self.genero = "mujer"
        elif opcion == "2":
            self.genero = "hombre"
    # 10. Funcion formateadora / Integradora 
    def mostrar_ficha_aventurero(self):
        estado_salud = self.evaluar_salud(self.hp)
        print(texto("=" * 40, Color.CIAN))
        print(texto(f"Ficha Aventura: {self.nombre.uper()}", Color.CIAN))
        print(texto("=" * 40, Color.CIAN))
        print(f"Nivel                   : {self.nivel}")
        print(f"Estado de Salud         : {estado_salud} ({self.hp} HP)")
        print(f"Oro en la mochila       : {self.oro} Monedas")
        print(f"Fuerza Alcanzada        : {self.fuerza} pts")
        print(f"Experencia              : {self.exp}/{self.exp_requerida} pts")
        print(f"Pociones de Vida        : {self.pociones}")
        print(texto("=" * 40, Color.CIAN))


