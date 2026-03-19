from exceptions.perro_error import PerroError

class Perro:

    def __init__(self, nombre: str, color: str, onomatopeya: str):
        self.nombre = nombre
        self.color = color
        self.onomatopeya = onomatopeya

    def saludar(self) -> str:
        if self.onomatopeya != 'guau':
            raise PerroError("Este perro hace sonidos raros, no parece dogo")
        
    
        
        return f"Hola, {self.nombre}, mucho gusto dogitou"
    
    def que(self) -> str:
        if self.color != ['negro', 'café', 'blanco', 'gris']:
            raise PerroError("Ostia, ¿Esto es un perro?")
        
        return f"Bonito colorsito tienes {self.nombre}"



        