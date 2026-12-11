

# Guiao de representacao do conhecimento
# -- Redes semanticas
#
# Inteligencia Artificial & Sistemas Inteligentes I
# DETI / UA
#


# Classe Relation, com as seguintes classes derivadas:
#     - Association - uma associacao generica entre duas entidades
#     - Subtype     - uma relacao de subtipo entre dois tipos
#     - Member      - uma relacao de pertenca de uma instancia a um tipo
#
from collections import Counter

class Relation:
    def __init__(self,e1,rel,e2):
        self.entity1 = e1
        self.name = rel
        self.entity2 = e2
    def __str__(self):
        return self.name + "(" + str(self.entity1) + "," + \
               str(self.entity2) + ")"
    def __repr__(self):
        return str(self)


# Subclasse Association
class Association(Relation):
    def __init__(self,e1,assoc,e2):
        Relation.__init__(self,e1,assoc,e2)

#   Exemplo:
#   a = Association('socrates','professor','filosofia')

# Subclasse Subtype
class Subtype(Relation):
    def __init__(self,sub,super):
        Relation.__init__(self,sub,"subtype",super)


#   Exemplo:
#   s = Subtype('homem','mamifero')

# Subclasse Member
class Member(Relation):
    def __init__(self,obj,type):
        Relation.__init__(self,obj,"member",type)

#   Exemplo:
#   m = Member('socrates','homem')

# classe Declaration
# -- associa um utilizador a uma relacao por si inserida
#    na rede semantica
#
class Declaration:
    def __init__(self,user,rel):
        self.user = user
        self.relation = rel
    def __str__(self):
        return "decl("+str(self.user)+","+str(self.relation)+")"
    def __repr__(self):
        return str(self)

#   Exemplos:
#   da = Declaration('descartes',a)
#   ds = Declaration('darwin',s)
#   dm = Declaration('descartes',m)

# classe SemanticNetwork
# -- composta por um conjunto de declaracoes
#    armazenado na forma de uma lista
#
class SemanticNetwork:
    def __init__(self,ldecl=None):
        self.declarations = [] if ldecl==None else ldecl
    def __str__(self):
        return str(self.declarations)
    def insert(self,decl):
        self.declarations.append(decl)
    def query_local(self,user=None,e1=None,rel=None,e2=None):
        self.query_result = \
            [ d for d in self.declarations
                if  (user == None or d.user==user)
                and (e1 == None or d.relation.entity1 == e1)
                and (rel == None or d.relation.name == rel)
                and (e2 == None or d.relation.entity2 == e2) ]
        return self.query_result
    def show_query_result(self):
        for d in self.query_result:
            print(str(d))

    # ex.1
    def list_associations(self):
        names = set()
        for d in self.declarations:
            if isinstance(d.relation, Association):
                names.add(d.relation.name)
        return names

    # ex.2
    def list_objects(self):
        obj = set()
        for d in self.declarations:
            if isinstance(d.relation, Member):
                obj.add(d.relation.entity1)
        return obj

    # ex. 3
    def list_users(self):
        users = set()
        for d in self.declarations:
            users.add(d.user)
        return users

    # ex. 4
    def list_types(self):
        types = set()
        for d in self.declarations:
            if isinstance(d.relation, Member):
                types.add(d.relation.entity2)
            if isinstance(d.relation, Subtype):
                types.add(d.relation.entity1)
                types.add(d.relation.entity2)
        return types

    # ex. 5
    def list_local_associations(self, entity):
        local_assocs = set()
        for d in self.declarations:
            if (isinstance(d.relation, Association) and (d.relation.entity1 == entity)):
                local_assocs.add(d.relation.name)
        return local_assocs

    # ex. 6
    def list_relations_by_user(self, user):
        rels = set()
        for d in self.declarations:
            if d.user == user:
                rels.add(d.relation.name)
        return rels

    # ex. 7
    def associations_by_user(self, user):
        assocs = set()
        for d in self.declarations:
            if isinstance(d.relation, Association) and (d.user == user):
                assocs.add(d.relation.name)
        return len(assocs)

    # ex. 8
    def list_local_associations_by_entity(self, entity):
        local_assocs = set()
        for d in self.declarations:
            if (isinstance(d.relation, Association) and (d.relation.entity1 == entity)):
                local_assocs.add((d.relation.name, d.user))
        return local_assocs

    # ex .9 - Importante
    def predecessor(self, e1, e2):
        for d in self.declarations:
            if (isinstance(d.relation, (Member, Subtype)) and d.relation.entity2 == e1):
                c = d.relation.entity1
                if d.relation.entity1 == e2 or self.predecessor(c, e2):
                    return True
        return False
    '''
    solucao do prof
    pd = [d.relaton.entity2 for d in self.declarations if (isinstance(d.relation, (Member, Subtype)) and (d.relation.entity1 == b))]

    if a in pd:
        return True

    return any[self.predecessor(a,p) for p in pd]
    '''

    # ex. 10
    def predecessor_path(self, e1, e2):
        if e1 == e2:
            return [e2]
        parents = [d.relation.entity2 for d in self.declarations if isinstance(d.relation, (Member, Subtype)) and d.relation.entity1 == e2]

        for p in parents:
            path = self.predecessor_path(e1, p)
            if path is not None:
                return path + [e2]

        return None

    # ex. 11.a
    def query(self, e1, rel=None):
        local_assocs = self.query_local(e1 = e1, rel = rel, rel_type = Association)
        parents = [d.relation.entity2 for d in self.declarations
                    if isinstance(d.relation, (Member, Subtype)) and d.relation.entity1 == e1]
        inherited_assocs = []
        for p in parents:
            inherited_assocs += self.query(p,rel)

        return local_assocs + inherited_assocs

    def query2(self,e1, rel = None):     #ex 11.b
            local_decls = [d for d in self.declarations
                            if d.relation.entity1 == e1 and (rel is None or d.relation.name==rel) ]

            parents = [d.relation.entity2 for d in self.declarations
                        if isinstance(d.relation, (Member, Subtype)) and d.relation.entity1 == e1]

            inherited_assocs = []
            for p in parents:
                inherited_assocs += self.query(p, rel)

            return local_decls + inherited_assocs

    def query_cancel(self, e, rel):     #ex.12
            local_assocs = self.query_local(e1 = e, rel = rel, rel_type = Association)
            if local_assocs: return local_assocs

            parents = [d.relation.entity2 for d in self.declarations
                        if isinstance(d.relation, (Member, Subtype)) and d.relation.entity1 == e]
            inherited_assocs = []
            for p in parents:
                inherited_assocs += self.query_cancel(p,rel)

            return inherited_assocs


        # ex. 13
    def query_down(self, rel_type, rel):
        childs = [d.relation.entity1 for d in self.declarations
            if isinstance(d.relation, (Member, Subtype)) and d.relation.entity2 == rel_type]

        res = []
        for c in childs:
            res += self.query_local(e1=c, rel=rel, rel_type=Association)
            res += self.query_down(c, rel)

        return res

    #ex.14
    def query_induce(self, rel_type, rel):
        desc_decls = self.query_down(rel_type, rel)
        vals = [d.relation.entity2 for d in desc_decls]

        if not vals:
            return None
        freq = Counter(vals)
        most_common_val, _ = freq.most_common(1)[0]
        return most_common_val
