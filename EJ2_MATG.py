#MATG
import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Mario")
print(Fore.LIGHTGREEN_EX + titulo + Style.RESET_ALL)

#MATG
def saludo(nombre):
    print(f"¡Hola {nombre}!")

saludo("Mario")