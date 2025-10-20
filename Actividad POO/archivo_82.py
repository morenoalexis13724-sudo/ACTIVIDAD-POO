class FeriaCientifica_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_proyectos):
        self.nombre = nombre
        self.num_proyectos = num_proyectos

    def iniciar_feria(self):
        print(f"La feria científica {self.nombre} ha iniciado con {self.num_proyectos} proyectos.")

    def finalizar_feria(self):
        print(f"La feria científica {self.nombre} ha finalizado.")

feria1 = FeriaCientifica_ELKIN_ALEXIS_MORENO_ROJAS("Innovadores Jóvenes", 12)
feria2 = FeriaCientifica_ELKIN_ALEXIS_MORENO_ROJAS("Ciencia Viva", 15)

feria1.iniciar_feria()
feria2.finalizar_feria()

