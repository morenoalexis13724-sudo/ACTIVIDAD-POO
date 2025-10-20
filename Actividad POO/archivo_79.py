class ParqueAcuatico_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_toboganes):
        self.nombre = nombre
        self.num_toboganes = num_toboganes

    def abrir_parque(self):
        print(f"El parque acuático {self.nombre} ha abierto con {self.num_toboganes} toboganes.")

    def cerrar_parque(self):
        print(f"El parque acuático {self.nombre} ha cerrado por hoy.")

parque1 = ParqueAcuatico_ELKIN_ALEXIS_MORENO_ROJAS("SplashWorld", 10)
parque2 = ParqueAcuatico_ELKIN_ALEXIS_MORENO_ROJAS("AquaFun", 7)

parque1.abrir_parque()
parque2.cerrar_parque()

