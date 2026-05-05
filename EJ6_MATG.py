#MATG
import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Mario")
print(Fore.LIGHTGREEN_EX + titulo + Style.RESET_ALL)

#MATG
def num(sample):
    return sum(sample)/len(sample)

print(num([4, 35, 12, 9, 5]))