# MATG
import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Mario")
print(Fore.LIGHTGREEN_EX + titulo + Style.RESET_ALL)


# MATG
def invoice(cantidad, IVA=21):
    return cantidad + cantidad*IVA/100

print(invoice(1000,10))
print(invoice(1000))