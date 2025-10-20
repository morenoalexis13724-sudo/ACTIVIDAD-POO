class LaboratorioQuimica_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_experimentos):
        self.nombre = nombre
        self.num_experimentos = num_experimentos

    def iniciar_experimento(self):
        print(f"El laboratorio {self.nombre} ha iniciado {self.num_experimentos} experimentos.")

    def finalizar_experimento(self):
        print(f"El laboratorio {self.nombre} ha finalizado los experimentos.")

lab1 = LaboratorioQuimica_ELKIN_ALEXIS_MORENO_ROJAS("ChemLab", 5)
lab2 = LaboratorioQuimica_ELKIN_ALEXIS_MORENO_ROJAS("Quimica Viva", 8)

lab1.iniciar_experimento()
lab2.finalizar_experimento()

