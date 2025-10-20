class EstacionTren_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_vagones):
        self.nombre = nombre
        self.num_vagones = num_vagones

    def salir_tren(self):
        print(f"El tren de la estación {self.nombre} con {self.num_vagones} vagones ha salido.")

    def llegar_tren(self):
        print(f"El tren de la estación {self.nombre} con {self.num_vagones} vagones ha llegado.")

estacion1 = EstacionTren_ELKIN_ALEXIS_MORENO_ROJAS("Central", 10)
estacion2 = EstacionTren_ELKIN_ALEXIS_MORENO_ROJAS("Norte", 8)

estacion1.salir_tren()
estacion2.llegar_tren()

