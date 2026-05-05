# MATG
import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Mario")
print(Fore.LIGHTGREEN_EX + titulo + Style.RESET_ALL)


# MATG
def factorial(n):
    tmp = 1
    for i in range(n):
        tmp *= i+1
    return tmp

print(factorial(4))