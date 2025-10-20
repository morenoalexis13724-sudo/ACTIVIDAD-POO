class Robot_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, funcion):
        self.nombre = nombre
        self.funcion = funcion

    def iniciar(self):
        print(f"El robot {self.nombre} está iniciando su función de {self.funcion}.")

    def detener(self):
        print(f"El robot {self.nombre} ha detenido su función de {self.funcion}.")

robot1 = Robot_ELKIN_ALEXIS_MORENO_ROJAS("RoboLimpio", "limpieza")
robot2 = Robot_ELKIN_ALEXIS_MORENO_ROJAS("RoboAyuda", "asistencia")

robot1.iniciar()
robot2.detener()

