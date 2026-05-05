# MATG
import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Mario")
print(Fore.LIGHTGREEN_EX + titulo + Style.RESET_ALL)


# MATG
def cuadrado(sample):
    list = []
    for i in sample:
        list.append(i**2)
    return list

print(cuadrado([1, 2, 3, 4, 5]))