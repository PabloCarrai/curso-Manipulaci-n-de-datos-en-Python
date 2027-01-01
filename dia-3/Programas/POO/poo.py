class Persona:
    """
    Esta es una clase donde se agregan todos los datos
    respecto a una persona
    """

    def __init__(self, nombre, edad):
        #   Todo lo que definamos en __init__ se corre
        #   al crear una instancia de la clase

        self.nombre = nombre
        self.edad = edad


p1 = Persona("Juan", 46)
print(p1.nombre)
print(p1.edad)
print(type(p1))
