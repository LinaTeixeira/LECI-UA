import functools

#Exercicio 1.1
def comprimento(lista):
    if lista == []:
        return 0
    else:
        return 1 + comprimento(lista[1:])

#Exercicio 1.2
def soma(lista):
    if lista == []:
        return 0
    return lista[0] + soma(lista[1:])

#Exercicio 1.3
def existe(lista, elem):
    if lista == []:
        return 0
    if lista[0] == elem:
        return 1
    return existe(lista[1:], elem)

#Exercicio 1.4
def concat(l1, l2):
    return l1 +l2

#Exercicio 1.5
def inverte(lista):
    if lista == []:
        return []
    return [lista[-1]] + inverte(lista[:-1])

#Exercicio 1.6
def capicua(lista):
    if lista == []:
        return False
    if lista[-1] == lista[0]:
        return True + capicua(lista[1:-1])

#Exercicio 1.7 # IMPORTANTE!!
def concat_listas(lista):
    if lista == []:
        return []
    return concat(lista[0], concat_listas(lista[1:]))

#Exercicio 1.8
def substitui(lista, original, novo):
    if lista == []:
        return []
    if lista[0] == original:
        lista[0] = novo
    return [lista[0]] + substitui(lista[1:], original, novo)

#Exercicio 1.9 # IMPORTANTE!!
def fusao_ordenada(lista1, lista2):
    if lista1 == []:
        return []
    if lista1[0] > lista2[0]:
        return [lista2[0]] + [lista1[0]] + fusao_ordenada(lista1[1:], lista2[1:])
    return [lista1[0]] + [lista2[0]] + fusao_ordenada(lista1[1:], lista2[1:])

#Exercicio 1.10
def lista_subconjuntos(lista):
    a = [x for x in lista[0] for lista in x]
    return a + lista_subconjuntos(lista[1:])


#Exercicio 2.1 # IMPORTANTE!!
def separar(lista):
    if lista == []:
        return ([],[])
    elems0, elems1 = separar(lista[1:])
    return ([lista[0][0]] + elems0, [lista[0][1]] + elems1)

#Exercicio 2.2
def remove_e_conta(lista, elem):
    num = [x for x in lista if x == elem]
    return (list(filter(lambda x: x != elem, lista)), len(num))

#Exercicio 3.1
def cabeca(lista):
    if lista == []:
        return None
    return lista[0]

#Exercicio 3.2
def cauda(lista):
    if lista == []:
        return None
    return lista[1:]

#Exercicio 3.3 # IMPORTANTE!!
def juntar(l1, l2):
    if len(l1) != len(l2):
        return None
    return list(zip(l1, l2))

#Exercicio 3.4
def menor(lista):
    if lista == []:
        return None
    return (functools.reduce(lambda x,y: x if x < y else y, lista))

#Exercicio 3.6
def max_min(lista):
    if lista == []:
        return None
    return (functools.reduce(lambda x,y: x if x > y else y, lista), menor(lista))
