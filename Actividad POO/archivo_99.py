class EscuelaCulinaria_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_estudiantes):
        self.nombre = nombre
        self.num_estudiantes = num_estudiantes

    def iniciar_clase(self):
        print(f"La escuela culinaria {self.nombre} ha iniciado clase con {self.num_estudiantes} estudiantes.")

    def finalizar_clase(self):
        print(f"La escuela culinaria {self.nombre} ha finalizado la clase.")

escuela1 = EscuelaCulinaria_ELKIN_ALEXIS_MORENO_ROJAS("Sabor y Técnica", 20)
escuela2 = EscuelaCulinaria_ELKIN_ALEXIS_MORENO_ROJAS("Cocina Creativa", 15)

escuela1.iniciar_clase()
escuela2.finalizar_clase()

