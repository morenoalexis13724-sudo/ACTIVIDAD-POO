class LaboratorioRobotica_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_proyectos):
        self.nombre = nombre
        self.num_proyectos = num_proyectos

    def iniciar_experimento(self):
        print(f"El laboratorio de robótica {self.nombre} ha iniciado {self.num_proyectos} proyectos.")

    def finalizar_experimento(self):
        print(f"El laboratorio de robótica {self.nombre} ha finalizado los experimentos.")

lab1 = LaboratorioRobotica_ELKIN_ALEXIS_MORENO_ROJAS("RoboLab Innovador", 6)
lab2 = LaboratorioRobotica_ELKIN_ALEXIS_MORENO_ROJAS("TecnoBots", 8)

lab1.iniciar_experimento()
lab2.finalizar_experimento()

