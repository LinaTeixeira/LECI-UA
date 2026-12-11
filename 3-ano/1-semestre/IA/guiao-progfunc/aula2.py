#Exercicio 4.1
from functools import reduce
from math import atan2, sqrt


impar = lambda x: x %2 != 0

#Exercicio 4.2
positivo = lambda x: x >= 0

#Exercicio 4.3
comparar_modulo = lambda x, y: abs(x) < abs(y)

#Exercicio 4.4
cart2pol = lambda x, y: (sqrt(x**2 + y**2),atan2(y,x))

#Exercicio 4.5
ex5 = None #n entendi nada

#Exercicio 4.6
def quantificador_universal(lista, f):
    return all(map(f, lista))

#Exercicio 4.8
def subconjunto(lista1, lista2):
    return quantificador_universal(lista1, lambda x: x in lista2)
#   return all(map(lambda x: x in lista2, l1))

#Exercicio 4.9
def menor_ordem(lista, f):
    return reduce(lambda x,y: x if f(x,y) else y, lista)

#Exercicio 4.10
def menor_e_resto_ordem(lista, f):
    a = menor_ordem(lista, f)
    return (a, list(filter(lambda x: x != a, lista)))

#Exercicio 5.2
def ordenar_seleccao(lista, ordem):
    if lista == []:
        return []
    menor, resto = menor_e_resto_ordem(lista, ordem)
    return [menor] + ordenar_seleccao(resto, ordem)
