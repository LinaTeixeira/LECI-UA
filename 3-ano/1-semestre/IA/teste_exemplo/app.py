#encoding: utf8

from curses import keyname

from strips import *
from semanticnetwork import *
from constraintsearch import *




class MyNode(SearchNode):

    def __init__(self,state,parent,actioncost):
        super().__init__(state,parent,actioncost)
        #ADD HERE ANY CODE YOU NEED
    # if needed, auxiliary methods can be added here

class MyTree(SearchTree):

    def __init__(self,problem, strategy='breadth'):
        super().__init__(problem,strategy)
        #ADD HERE ANY CODE YOU NEED
        self.visited = [problem.initial]

    def uniform_add_to_open(self,lnewnodes):
        #IMPLEMENT HERE
        self.open_nodes.extend(lnewnodes)
        self.open_nodes.sort(key=lambda node: node.cost)

    def search2(self,graphsearch=False):
        #IMPLEMENT HERE
        while self.open_nodes != []:
            node = self.open_nodes.pop(0)
            if self.problem.goal_test(node.state):
                self.solution = node
                self.terminal = len(self.open_nodes)+1
                return self.get_path(node)
            self.non_terminal += 1
            lnewnodes = []
            for a in self.problem.domain.actions(node.state):
                newstate = self.problem.domain.result(node.state,a)

                if (not graphsearch and newstate not in self.get_path(node)) or \
                   (graphsearch and newstate not in self.visited):
                    if graphsearch:
                        self.visited.append(newstate)
                    ac = self.problem.domain.cost(node.state, a)
                    newnode = SearchNode(newstate, node, ac)
                    lnewnodes.append(newnode)

            self.add_to_open(lnewnodes)
        return None
    # if needed, auxiliary methods can be added here

class MySTRIPS(STRIPS):

    def result(self,state,action):
        # IMPLEMENT HERE
        if set(action).issubset(state):
            return set(state) + set(action.neg) | set(action.pos)
        return None

    def simulate_plan(self,state,plan):
        # IMPLEMENT HERE
        pass
    # if needed, auxiliary methods can be added here

class MySN(SemanticNetwork):
    def __init__(self):
        SemanticNetwork.__init__(self)
        # ADD CODE HERE IF NEEDED
        pass

    def inspect_local_relations(self,e1,relname=None,e2=None):
        # IMPLEMENT HERE
        pass

    def query_local_assoc(self,entity,assoc):
        # IMPLEMENT HERE
        pass
    # if needed, auxiliary methods can be added here


class MyCS(ConstraintSearch):

    def __init__(self,domains,constraints):
        ConstraintSearch.__init__(self,domains,constraints)
        # ADD CODE HERE IF NEEDED
        pass

    def propagate(self,domains,var):
        # IMPLEMENT HERE
        while var != []:
            (xi, xj) = domains[var[0]], domains[var[1]]
            constr = self.constraints[xi,xj]
            newdomain=[yi for yi in domains[xi] if any(constr(xi,yi,xj,yj) for yj in domains[xj])]
            if len(newdomain) < len(domains[xj]):
                domains[xj] = newdomain
                newedges = [e for e in self.constraints.keys() if e[1]==xj]
                var.extend(newedges)
        return domains
    # if needed, auxiliary methods can be added here
