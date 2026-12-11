from app import *

import math
import time


# -------------------------------------------------------------
# Tree search - cities
# -------------------------------------------------------------

class Cidades(SearchDomain):
    def __init__(self,connections, coordinates):
        self.connections = connections
        self.coordinates = coordinates
    def actions(self,city):
        actlist = []
        for (C1,C2,D) in self.connections:
            if (C1==city):
                actlist += [(C1,C2)]
            elif (C2==city):
               actlist += [(C2,C1)]
        return actlist 
    def result(self,city,action):
        (C1,C2) = action
        if C1==city:
            return C2
    def cost(self, city, action):
        C1, C2 = action
        if C1==city:
            for (x1, x2, d) in self.connections:
                if (x1, x2) == action or (x2, x1) == action:
                    return d
    def heuristic(self, city, goal_city):
        pass
    def satisfies(self, city, goal_city):
        return goal_city==city


cidades_portugal = Cidades( 
                    # Ligacoes por estrada
                    [
                      ('Coimbra', 'Leiria', 73),
                      ('Aveiro', 'Agueda', 35),
                      ('Porto', 'Agueda', 79),
                      ('Agueda', 'Coimbra', 45),
                      ('Viseu', 'Agueda', 78),
                      ('Aveiro', 'Porto', 78),
                      ('Aveiro', 'Coimbra', 65),
                      ('Figueira', 'Aveiro', 77),
                      ('Braga', 'Porto', 57),
                      ('Viseu', 'Guarda', 75),
                      ('Viseu', 'Coimbra', 91),
                      ('Figueira', 'Coimbra', 52),
                      ('Leiria', 'Castelo Branco', 169),
                      ('Figueira', 'Leiria', 62),
                      ('Leiria', 'Santarem', 78),
                      ('Santarem', 'Lisboa', 82),
                      ('Santarem', 'Castelo Branco', 160),
                      ('Castelo Branco', 'Viseu', 174),
                      ('Santarem', 'Evora', 122),
                      ('Lisboa', 'Evora', 132),
                      ('Evora', 'Beja', 105),
                      ('Lisboa', 'Beja', 178),
                      ('Faro', 'Beja', 147),
                      # extra
                      ('Braga', 'Guimaraes', 25),
                      ('Porto', 'Guimaraes', 44),
                      ('Guarda', 'Covilha', 46),
                      ('Viseu', 'Covilha', 57),
                      ('Castelo Branco', 'Covilha', 62),
                      ('Guarda', 'Castelo Branco', 96),
                      ('Lamego','Guimaraes', 88),
                      ('Lamego','Viseu', 47),
                      ('Lamego','Guarda', 64),
                      ('Portalegre','Castelo Branco', 64),
                      ('Portalegre','Santarem', 157),
                      ('Portalegre','Evora', 194) ],

                    # City coordinates
                     { 'Aveiro': (41,215),
                       'Figueira': ( 24, 161),
                       'Coimbra': ( 60, 167),
                       'Agueda': ( 58, 208),
                       'Viseu': ( 104, 217),
                       'Braga': ( 61, 317),
                       'Porto': ( 45, 272),
                       'Lisboa': ( 0, 0),
                       'Santarem': ( 38, 59),
                       'Leiria': ( 28, 115),
                       'Castelo Branco': ( 140, 124),
                       'Guarda': ( 159, 204),
                       'Evora': (120, -10),
                       'Beja': (125, -110),
                       'Faro': (120, -250),
                       #extra
                       'Guimaraes': ( 71, 300),
                       'Covilha': ( 130, 175),
                       'Lamego' : (125,250),
                       'Portalegre': (130,170) }
                     )

p = SearchProblem(cidades_portugal,'Braga','Faro')

t = MyTree(p,'uniform')
print('\nsearch() - uniform:')
print(t.search(),t.solution.cost,t.terminal, t.non_terminal)

t = MyTree(p,'breadth')
print('\nsearch2() - breadth:')
print(t.search2(),t.solution.cost,t.terminal, t.non_terminal)

t = MyTree(p,'breadth')
print('\nsearch2() - breadth - graphsearch:')
print(t.search2(True),t.solution.cost,t.terminal, t.non_terminal)

t = MyTree(p,'uniform')
print('\nsearch2() - uniform:')
print(t.search2(),t.solution.cost,t.terminal, t.non_terminal)

t = MyTree(p,'uniform')
print('\nsearch2() - uniform - graphsearch:')
print(t.search2(True),t.solution.cost,t.terminal, t.non_terminal)

print()

# -------------------------------------------------------------
# Tree search - blocks world
# -------------------------------------------------------------


# Blocks world predicates

class Floor(Predicate):
    def __init__(self,block):
        self.args = [block]

class On(Predicate):
    def __init__(self,b1,b2):
        self.args = [b1,b2]

class Free(Predicate):
    def __init__(self,block):
        self.args = [block]

class Holds(Predicate):
    def __init__(self,block):
        self.args = [block]

class HandFree(Predicate):
    def __init__(self):
        self.args = []


# Blocks world operators

X='X'
Y='Y'
Z='Z'

class Stack(Operator):
    args = [X,Y]
    pc   = [Holds(X),Free(Y)]
    neg  = [Holds(X),Free(Y)]
    pos  = [On(X,Y),HandFree(),Free(X)]

class Unstack(Operator):
    args = [X,Y]
    pc   = [On(X,Y),HandFree(),Free(X)]
    neg  = [On(X,Y),HandFree(),Free(X)]
    pos  = [Holds(X),Free(Y)]

class Putdown(Operator):
    args = [X]
    pc   = [Holds(X)]
    neg  = [Holds(X)]
    pos  = [Floor(X),HandFree(),Free(X)]
    
class Pickup(Operator):
    args = [X]
    pc   = [Floor(X),HandFree(),Free(X)]
    neg  = [Floor(X),HandFree(),Free(X)]
    pos  = [Holds(X)]
    
bwdomain = MySTRIPS()

a='a'
b='b'
c='c'
d='d'
e='e'

initial_state = { Floor(a), Floor(b), Floor(d), Holds(e), On(c,d), 
                      Free(a), Free(b), Free(c) }
#    _
#   / \
#  |  (e)
#  |
#  |                  |c|
# _|___|a|____|b|_____|d|_    
# 


plan = [ Putdown.instanciate([e]), 
         Pickup.instanciate([b]),
         Stack.instanciate([b,a]),
         Unstack.instanciate([c,d]),
         Stack.instanciate([c,b]),
         Pickup.instanciate([d]),
         Stack.instanciate([d,c]) ]
print('Blocks world final state:', bwdomain.simulate_plan(initial_state,plan))

print()

# -------------------------------------------------------------
# Semantic Networks
# -- example adapted from the practical classes
# -------------------------------------------------------------


z = MySN()

z.insert('descartes',Subtype('mammal','vertebrate'))
z.insert('darwin',Subtype('mammal','vertebrate'))
z.insert('darwin',AssocSome('mammal','likes','milk'))

z.insert('descartes',Subtype('man','mammal'))
z.insert('darwin',Subtype('man','mammal'))
z.insert('darwin',AssocSome('man','likes','meat'))
z.insert('bacon',AssocOne('man','likes','vegetables'))

z.insert('bacon',AssocSome('philosopher','likes','philosophy'))

z.insert('descartes',Member('socrates','man'))
z.insert('damasio',Member('socrates','philosopher'))
z.insert('descartes',AssocSome('socrates','professorOf','philosophy'))
z.insert('descartes',AssocSome('socrates','professorOf','mathematics'))
z.insert('simao',AssocSome('socrates','professorOf','mathematics'))
z.insert('simao',AssocOne('socrates','hasFather','sophroniscus'))
z.insert('nunes',AssocOne('socrates','hasFather','sophroniscus'))
z.insert('aristotle',AssocOne('socrates','hasFather','plato'))
z.insert('simao',AssocOne('socrates','hasMother','phaenarete'))
z.insert('socrates',AssocSome('socrates','likes','sophroniscus'))
z.insert('sophroniscus',AssocSome('socrates','likes','phaenarete'))
z.insert('bacon',AssocSome('socrates','likes','mathematics'))
z.insert('bacon',AssocSome('socrates','dislikes','meat'))


z.insert('descartes',Member('plato','man'))
z.insert('descartes',AssocSome('plato','professorOf','philosophy'))
z.insert('simao',AssocSome('plato','professorOf','philosophy'))
z.insert('simao',AssocSome('aristotle','hasFather','ariston'))

z.insert('descartes',Member('aristotle','man'))
z.insert('simao',AssocOne('aristotle','hasFather','nicomachus'))

z.addInverse('hasFather','fatherOf')
z.addInverse('professorOf','hasProfessor')


print('\nz.inspect_local_relations(aristotle,e2=nicomachus):')
print(z.inspect_local_relations('aristotle',e2='nicomachus'))

print('\nz.inspect_local_relations(aristotle):')
print(z.inspect_local_relations('aristotle'))

print('\nz.inspect_local_relations(plato):')
print(z.inspect_local_relations('plato'))

print('\nz.query_local_assoc(socrates,professorOf):')
print(z.query_local_assoc('socrates','professorOf'))

print('\nz.query_local_assoc(man,likes):')
print(z.query_local_assoc('man','likes'))

print()


# -------------------------------------------------------------
# Constraint Search
# -- The TWO + TWO = FOUR puzzle
# -------------------------------------------------------------


variables = ['F','O','R','T','U','W']

digits = list(range(0,10))

domains = { v:digits for v in variables if v!='F' }
domains['F']  = [0,1]
domains['X1'] = [0,1]
domains['X2'] = [0,1]


domains['ORX1'] = [(0, 0, 0), (1, 2, 0), (2, 4, 0), (3, 6, 0), (4, 8, 0), (5, 0, 1), (6, 2, 1), (7, 4, 1), (8, 6, 1), (9, 8, 1)]

domains['WX1UX2'] = [(0, 0, 0, 0), (0, 1, 1, 0), (1, 0, 2, 0), (1, 1, 3, 0), (2, 0, 4, 0), (2, 1, 5, 0), (3, 0, 6, 0), (3, 1, 7, 0), (4, 0, 8, 0), (4, 1, 9, 0), (5, 0, 0, 1), (5, 1, 1, 1), (6, 0, 2, 1), (6, 1, 3, 1), (7, 0, 4, 1), (7, 1, 5, 1), (8, 0, 6, 1), (8, 1, 7, 1), (9, 0, 8, 1), (9, 1, 9, 1)]

domains['TX2OF'] = [(0, 0, 0, 0), (0, 1, 1, 0), (1, 0, 2, 0), (1, 1, 3, 0), (2, 0, 4, 0), (2, 1, 5, 0), (3, 0, 6, 0), (3, 1, 7, 0), (4, 0, 8, 0), (4, 1, 9, 0), (5, 0, 0, 1), (5, 1, 1, 1), (6, 0, 2, 1), (6, 1, 3, 1), (7, 0, 4, 1), (7, 1, 5, 1), (8, 0, 6, 1), (8, 1, 7, 1), (9, 0, 8, 1), (9, 1, 9, 1)]


constraints = [((u,w),(lambda v1,x1,v2,x2:x1!=x2)) for u in variables for w in variables if u!=w]

constraints += [ (edge,lambda var,val,auxvar,auxval : val==auxval[0]) 
    for edge in [('O','ORX1'),('W','WX1UX2'),('T','TX2OF')] ]
constraints += [ (edge,lambda auxvar,auxval,var,val : val==auxval[0]) 
    for edge in [('ORX1','O'),('WX1UX2','W'),('TX2OF','T')] ]

constraints += [ (edge,lambda var,val,auxvar,auxval : val==auxval[1]) 
    for edge in [('R','ORX1'),('X1','WX1UX2'),('X2','TX2OF')] ]
constraints += [ (edge,lambda auxvar,auxval,var,val : val==auxval[1]) 
    for edge in [('ORX1','R'),('WX1UX2','X1'),('TX2OF','X2')] ]

constraints += [ (edge,lambda var,val,auxvar,auxval : val==auxval[2]) 
    for edge in [('X1','ORX1'),('U','WX1UX2'),('O','TX2OF')] ]
constraints += [ (edge,lambda auxvar,auxval,var,val : val==auxval[2]) 
    for edge in [('ORX1','X1'),('WX1UX2','U'),('TX2OF','O')] ]

constraints += [ (edge,lambda var,val,auxvar,auxval : val==auxval[3]) 
    for edge in [('X2','WX1UX2'),('F','TX2OF')] ]
constraints += [ (edge,lambda auxvar,auxval,var,val : val==auxval[3]) 
    for edge in [('WX1UX2','X2'),('TX2OF','F')] ]

cs = MyCS(domains,dict(constraints))

print("TWO+TWO=FOUR solution:",cs.search(),'; calls=',cs.calls)



