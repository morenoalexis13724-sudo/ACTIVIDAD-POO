class Juego_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, jugadores):
        self.nombre = nombre
        self.jugadores = jugadores

    def iniciar(self):
        print(f"El juego {self.nombre} ha comenzado con {self.jugadores} jugadores.")

    def finalizar(self):
        print(f"El juego {self.nombre} ha finalizado.")

juego1 = Juego_ELKIN_ALEXIS_MORENO_ROJAS("Aventureros del Bosque", 4)
juego2 = Juego_ELKIN_ALEXIS_MORENO_ROJAS("Carrera Espacial", 2)

juego1.iniciar()
juego2.finalizar()

