class Observatorio_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, tipo_cielo):
        self.nombre = nombre
        self.tipo_cielo = tipo_cielo

    def observar_estrellas(self):
        print(f"El observatorio {self.nombre} está observando el cielo {self.tipo_cielo}.")

    def registrar_evento(self):
        print(f"El observatorio {self.nombre} ha registrado un evento astronómico.")

observatorio1 = Observatorio_ELKIN_ALEXIS_MORENO_ROJAS("SkyWatch", "nocturno")
observatorio2 = Observatorio_ELKIN_ALEXIS_MORENO_ROJAS("AstroLab", "diurno")

observatorio1.observar_estrellas()
observatorio2.registrar_evento()

