from constraintsearch import *

amigos = ["Andre", "Bernardo", "Claudio"]

def amigo_constraint(a1, t1,a2,t2):
    b1,c1 = t1
    b2,c2 = t2
    # nao ha clone
    if b1 == b2 or c1==c2:
        return False
    # ninguem leva a propria bicicleta/chapeu
    if a1==b1 or a1==c1 or a2==b2 or a2==c2:
        return False
    # nao pode andar na bicicleta de um amigo e ter o seu chapeu tambem
    if b1 == c1 or b2 == c2:
        return False
    return True

def make_constrain_graph(n):
    return {(X,Y):amigo_constraint for X in amigos for Y in amigos if X !=Y}

def make_domains(amigos, chapeu, bicicletas):
    return {amigo:[(chapeu,bicicletas) for chapeu in amigos for bicicletas in amigos] for amigo in amigos}

chapeu = {
    "A": "BC",
    "B": "AC",
    "C": "AB"
}
bicicletas = {
    "A": "BC",
    "B": "AC",
    "C": "AB"
}
cs = ConstraintSearch(make_domains(amigos, chapeu, bicicletas), make_constrain_graph(6))
print(cs.search())
print(cs.calls)
