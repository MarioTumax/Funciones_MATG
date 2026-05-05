#MATG
import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Mario")
print(Fore.LIGHTGREEN_EX + titulo + Style.RESET_ALL)

#MATG
def cuadrado(sample):
    list = []
    for i in sample:
        list.append(i**2)
    return list

def estadistica(sample):
    stat = {}
    stat['media'] = sum(sample)/len(sample)
    stat['varianza'] = sum(cuadrado(sample))/len(sample)-stat['media']**2
    stat['desviacion tipica'] = stat['varianza']**0.5
    return stat

print(estadistica([1, 2, 3, 4, 5]))


