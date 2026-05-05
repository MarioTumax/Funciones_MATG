# MATG
import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Mario")
print(Fore.LIGHTGREEN_EX + titulo + Style.RESET_ALL)


# MATG
def contador_palabras(texto):
    texto = texto.split()
    palabras = {}
    for i in text:
        if i in palabras:
            palabras[i] += 1
        else:
            palabras[i] = 1
    return palabras

def mas_repetidas(palabras):
    palabras_maximas = ""
    maxima_frecuencia = 0
    for palabras, frecuencia in palabras.items():
        if frecuencia > maxima_frecuencia:
            palabras_maximas = palabras
            maxima_frecuencia = frecuencia
    return palabras_maximas, maxima_frecuencia

text = "ultimo ejercicio"
print(contador_palabras(text))
print(mas_repetidas(contador_palabras(text)))



