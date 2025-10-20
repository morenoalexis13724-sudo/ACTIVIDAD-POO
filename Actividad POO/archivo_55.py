class LaboratorioInformatica_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_computadoras):
        self.nombre = nombre
        self.num_computadoras = num_computadoras

    def iniciar_practica(self):
        print(f"El laboratorio {self.nombre} ha iniciado una práctica con {self.num_computadoras} computadoras.")

    def apagar_laboratorio(self):
        print(f"El laboratorio {self.nombre} ha sido apagado.")

lab1 = LaboratorioInformatica_ELKIN_ALEXIS_MORENO_ROJAS("TecnoLab", 20)
lab2 = LaboratorioInformatica_ELKIN_ALEXIS_MORENO_ROJAS("InnovaLab", 15)

lab1.iniciar_practica()
lab2.apagar_laboratorio()

