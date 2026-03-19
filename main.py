from entidades.perro import Perro
from exceptions.perro_error import PerroError
from colorama import init, Fore
from txtanim import typewriter
init()

try:
    print("Ingrese el nombre del perro")
    nombre = input(("Nommbre perro: "))

    print("Ingresa el color del perro")
    color = input(("Color del perro: "))

    print("¿Como hace su perro?")
    onomatopeya = input(("Sonido que hace el perro: " ))

    perro = Perro(nombre, color, onomatopeya)

    saludo = perro.saludar()
    #print(Fore.RED + saludo)
    typewriter(saludo, speed=0.05)
except ValueError:
    print("Valor invalido")
except PerroError as ex:
    print(ex.mensaje)