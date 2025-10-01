from abc import ABC, abstractclassmethod
#Creamos la clase abstracta (persona)
class persona():
    @abstractclassmethod
    def __init__(self, nombre, apellido, edad, direccion):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad 
        self.direccion = direccion
    @abstractclassmethod
    def saludar(self):
        pass

#Creamos otra clase a partir de la clase abstracta (cocinero)
class cocinero(persona):
    def __init__(self, nombre, apellido, edad, direccion, habilidad_cuchillo, seguridad_alimentaria):
        super().__init__(nombre, apellido, edad, direccion)
        self.habilidad_cuchillo = habilidad_cuchillo
        self.seguridad_alimentaria = seguridad_alimentaria
    def saludar(self):
        return f"Hola soy el cocinero {self.nombre} {self.apellido}"
#Creamos objetos
objeto1 = cocinero("Jose", "Perez", 48, "Huaycan", "3/5", "true")
#Mostrar los datos
print(objeto1.saludar())