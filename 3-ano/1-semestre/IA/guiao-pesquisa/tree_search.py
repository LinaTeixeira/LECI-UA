
# Module: tree_search
#
# This module provides a set o classes for automated
# problem solving through tree search:
#    SearchDomain  - problem domains
#    SearchProblem - concrete problems to be solved
#    SearchNode    - search tree nodes
#    SearchTree    - search tree with the necessary methods for searhing
#
#  (c) Luis Seabra Lopes
#  Introducao a Inteligencia Artificial, 2012-2020,
#  Inteligência Artificial, 2014-2026

from abc import ABC, abstractmethod

# Dominios de pesquisa
# Permitem calcular
# as accoes possiveis em cada estado, etc
class SearchDomain(ABC):

    # construtor
    @abstractmethod
    def __init__(self):
        pass

    # lista de accoes possiveis num estado
    @abstractmethod
    def actions(self, state):
        pass

    # resultado de uma accao num estado, ou seja, o estado seguinte
    @abstractmethod
    def result(self, state, action):
        pass

    # custo de uma accao num estado
    @abstractmethod
    def cost(self, state, action):
        pass

    # custo estimado de chegar de um estado a outro
    @abstractmethod
    def heuristic(self, state, goal):
        pass

    # test if the given "goal" is satisfied in "state"
    @abstractmethod
    def satisfies(self, state, goal):
        pass


# Problemas concretos a resolver
# dentro de um determinado dominio
class SearchProblem:
    def __init__(self, domain, initial, goal):
        self.domain = domain
        self.initial = initial
        self.goal = goal
    def goal_test(self, state):
        return self.domain.satisfies(state,self.goal)

# Nos de uma arvore de pesquisa
class SearchNode:
    def __init__(self,state,parent, cost=0, heuristic = 0, action=None):
        self.state = state
        self.parent = parent
        self.cost = cost       # ex.8
        self.heuristic = heuristic  # ex.11
        self.action = action
        if parent is None:
            self.depth = 0
        else:
            self.depth = parent.depth + 1

    def __str__(self):
        return "no(" + str(self.state) + "," + str(self.parent) + ")"
    def __repr__(self):
        return str(self)

# Arvores de pesquisa
class SearchTree:

    @property       #ex. 3
    def length(self):
        if self.solution is not None:
            return self.solution.depth
        return None

    @property       # ex.6
    def avg_branching(self):
        if self.non_terminals == 0:
            return None
        childs =(self.terminals + self.non_terminals -1)    # nós filhos são todos os nós menos a raiz
        parents = self.non_terminals
        return childs/parents

    @property       # ex.9
    def cost(self):
        if self.solution is not None:
            return self.solution.cost
        return None

    # construtor
    def __init__(self,problem, strategy='breadth', limit=None):
        self.problem = problem

        root_heuristic = self.problem.domain.heuristic(problem.initial, problem.goal)   #ex. 13
        root = SearchNode(problem.initial, None, heuristic=root_heuristic)

        self.open_nodes = [root]
        self.strategy = strategy
        self.solution = None
        self.limit = limit # ex.4
        self.average_depth = 0
        self.plan = None

    # obter o caminho (sequencia de estados) da raiz ate um no
    def get_path(self,node):
        if node.parent == None: #ex. 2
            return [node.state]
        path = self.get_path(node.parent)
        path += [node.state]
        return(path)

    def get_plan(self, node):
        if node.parent == None:
            return []
        plan = self.get_plan(node.parent)
        plan += [node.action]
        return plan



    # procurar a solucao
    def search(self, limit=None):
        self.non_terminals = 0  # ex.5
        self.terminals = 0  # ex.5
        self.highest_cost_nodes = [self.open_nodes[0]]    #ex. 15: lista de nós mais custosos começa com a raiz
        self.total_depth = 0

        if limit is None: limit = self.limit
        while self.open_nodes != []:
            node = self.open_nodes.pop(0)
            if self.problem.goal_test(node.state):
                self.terminals = len(self.open_nodes) + 1   # ex.5: node é solução -> todos os nos abertos são terminais (+1 para o proprio node)
                self.solution = node
                 #ex.16:
                     # antes de devolvermos a solucao calculamos o avg_depth
                self.average_depth = self.total_depth / (self.terminals + self.non_terminals)

                self.plan = self.get_plan(node)
                return self.get_path(node)
            self.non_terminals += 1     # ex.5: node não é a solução -> é não terminal
            lnewnodes = []

            if limit is None or node.depth < limit:       # ex.4

                for a in self.problem.domain.actions(node.state):
                    newstate = self.problem.domain.result(node.state,a) # newstate é o resultado de action(a) em state
                    if newstate not in self.get_path(node):     #ex. 1

                                                                        # ex.8: { custo acumulado =
                        action_cost = self.problem.domain.cost(node.state, a) # custo da ação +
                        newcost= node.cost + action_cost                      # custo acumulado do nó }

                        newheuristic = self.problem.domain.heuristic(newstate, self.problem.goal)  #ex.12/13
                        newnode = SearchNode(newstate,node, newcost, newheuristic, a)
                        # ex.15: vemos se o newnode tem maior custo, se tiver substituimos a lista
                        if newnode.cost > self.highest_cost_nodes[0].cost:
                            self.highest_cost_nodes = [newnode]
                        elif newnode.cost == self.highest_cost_nodes[0].cost:
                            self.highest_cost_nodes.append(newnode)

                        self.total_depth += newnode.depth   # ex.16
                        lnewnodes.append(newnode)
                self.add_to_open(lnewnodes)
        return None

    # juntar novos nos a lista de nos abertos de acordo com a estrategia
    def add_to_open(self,lnewnodes):
        if self.strategy == 'breadth':
            self.open_nodes.extend(lnewnodes)
        elif self.strategy == 'depth':
            self.open_nodes[:0] = lnewnodes
        elif self.strategy == 'uniform':    # ex.10
            self.open_nodes.extend(lnewnodes)
            self.open_nodes.sort(key=lambda node: node.cost)
        elif self.strategy == 'greedy': #ex.13
            self.open_nodes.extend(lnewnodes)
            self.open_nodes.sort(key= lambda node: node.heuristic)
        elif self.strategy == 'a*':     # ex.14
            self.open_nodes.extend(lnewnodes)
            self.open_nodes.sort(key= lambda node: node.heuristic + node.cost)
