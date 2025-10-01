from abc import ABC, abstractclassmethod
#Creamos la clase abstracta (persona)
class persona():
    @abstractclassmethod
    def __init__(self, nombre, apellido, edad, correo):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad 
        self.correo = correo
    @abstractclassmethod
    def saludar(self):
        pass

#Creamos otra clase a partir de la clase abstracta (chofer)
class chofer(persona):
    def __init__(self, nombre, apellido, edad, direccion, seguridad_vial, conocimiento_normas_transito):
        super().__init__(nombre, apellido, edad, direccion)
        self.seguridad_vial = seguridad_vial
        self.conocimiento_normas_transito = conocimiento_normas_transito
    def saludar(self):
        return f"Hola soy tu chofer {self.nombre} {self.apellido}"
#Creamos objetos
objeto1 = chofer("Manuel", "Garcia", 30, "Ate", "trur", "true")
#Mostrar los datos
print(objeto1.saludar())