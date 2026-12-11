from constraintsearch import *

region = ['A', 'B', 'C', 'D', 'E']
colors = ['red', 'blue', 'green', 'yellow', 'white']

def different_color(r1, c1, r2, c2):
    return c1 != c2

adj = {
    "A" : "BED",
    "B" : "AEC",
    "C" : "BED",
    "D" : "AEC",
    "E" : "ABCD"
}

def make_domains(regions, colors):
    return { r: list(colors) for r in regions }

def make_constraints(adj):
    constraints = {}
    for r1, vizinhos in adj.items():
        for r2 in vizinhos:
            constraints[r1, r2] = different_color
    return constraints

cs = ConstraintSearch(make_domains(adj, colors[:4]), make_constraints(adj))
print(cs.search())
