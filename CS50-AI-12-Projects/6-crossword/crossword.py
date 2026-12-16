"""Crossword CSP solver."""
from dataclasses import dataclass
from collections import defaultdict
@dataclass(frozen=True)
class Variable:
    i:int; j:int; direction:str; length:int
    def cells(self):
        for k in range(self.length):
            yield (self.i, self.j+k) if self.direction=="across" else (self.i+k, self.j)
class Crossword:
    def __init__(self, structure, words):
        self.height=len(structure); self.width=len(structure[0]); self.structure=structure; self.words=set(words)
        self.variables=set()
        for i in range(self.height):
            for j in range(self.width):
                if structure[i][j] == "#": continue
                if j==0 or structure[i][j-1]=="#":
                    length=0
                    while j+length<self.width and structure[i][j+length]!="#": length+=1
                    if length>1: self.variables.add(Variable(i,j,"across",length))
                if i==0 or structure[i-1][j]=="#":
                    length=0
                    while i+length<self.height and structure[i+length][j]!="#": length+=1
                    if length>1: self.variables.add(Variable(i,j,"down",length))
    def neighbors(self, var):
        cells=set(var.cells())
        return {v for v in self.variables if v != var and cells.intersection(v.cells())}
    def overlap(self, x, y):
        for i,a in enumerate(x.cells()):
            for j,b in enumerate(y.cells()):
                if a==b: return i,j
        return None

class CrosswordCreator:
    def __init__(self, crossword):
        self.crossword=crossword
        self.domains={v:set(w for w in crossword.words if len(w)==v.length) for v in crossword.variables}
    def letter_grid(self, assignment):
        grid=[[None for _ in range(self.crossword.width)] for _ in range(self.crossword.height)]
        for v,w in assignment.items():
            for cell,ch in zip(v.cells(),w): grid[cell[0]][cell[1]]=ch
        return grid
    def enforce_node_consistency(self):
        for v in self.domains: self.domains[v]={w for w in self.domains[v] if len(w)==v.length}
    def revise(self,x,y):
        overlap=self.crossword.overlap(x,y)
        if overlap is None: return False
        i,j=overlap; remove={wx for wx in self.domains[x] if not any(wx[i]==wy[j] for wy in self.domains[y])}
        self.domains[x]-=remove
        return bool(remove)
    def ac3(self, arcs=None):
        queue=list(arcs) if arcs is not None else [(x,y) for x in self.crossword.variables for y in self.crossword.neighbors(x)]
        while queue:
            x,y=queue.pop(0)
            if self.revise(x,y):
                if not self.domains[x]: return False
                queue.extend((z,x) for z in self.crossword.neighbors(x) if z != y)
        return True
    def assignment_complete(self,a): return set(a)==self.crossword.variables
    def consistent(self,a):
        if len(set(a.values())) != len(a): return False
        for v,w in a.items():
            if len(w)!=v.length or w not in self.crossword.words: return False
        for x in a:
            for y in self.crossword.neighbors(x):
                if y in a:
                    ov=self.crossword.overlap(x,y)
                    if ov and a[x][ov[0]] != a[y][ov[1]]: return False
        return True
    def order_domain_values(self,var,assignment):
        def conflicts(word):
            total=0
            for n in self.crossword.neighbors(var):
                if n in assignment: continue
                ov=self.crossword.overlap(var,n)
                if ov: total += sum(word[ov[0]] != other[ov[1]] for other in self.domains[n])
            return total
        return sorted(self.domains[var], key=lambda w:(conflicts(w),w))
    def select_unassigned_variable(self,assignment):
        un=[v for v in self.crossword.variables if v not in assignment]
        return min(un,key=lambda v:(len(self.domains[v]),-len(self.crossword.neighbors(v)),v.i,v.j,v.direction))
    def backtrack(self,assignment):
        if self.assignment_complete(assignment): return assignment
        var=self.select_unassigned_variable(assignment)
        for value in self.order_domain_values(var,assignment):
            trial=dict(assignment); trial[var]=value
            if self.consistent(trial):
                saved={v:set(d) for v,d in self.domains.items()}
                self.domains[var]={value}
                if self.ac3() and all(self.domains.values()):
                    result=self.backtrack(trial)
                    if result is not None: return result
                self.domains=saved
        return None
    def solve(self):
        self.enforce_node_consistency()
        if not self.ac3(): return None
        return self.backtrack({})
