"""Find the shortest chain of actors connecting two people."""
import csv
import sys
from collections import deque

class Node:
    def __init__(self, state, parent, action):
        self.state, self.parent, self.action = state, parent, action

class StackFrontier:
    def __init__(self): self.frontier = []
    def add(self, node): self.frontier.append(node)
    def contains_state(self, state): return any(n.state == state for n in self.frontier)
    def empty(self): return not self.frontier
    def remove(self):
        if self.empty(): raise Exception("empty frontier")
        return self.frontier.pop()

class QueueFrontier(StackFrontier):
    def remove(self):
        if self.empty(): raise Exception("empty frontier")
        return self.frontier.pop(0)

names, people, movies = {}, {}, {}

def load_data(directory):
    with open(f"{directory}/people.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            people[row["id"]] = {"name": row["name"], "birth": row["birth"], "movies": set()}
            names.setdefault(row["name"].lower(), set()).add(row["id"])
    with open(f"{directory}/movies.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            movies[row["id"]] = {"title": row["title"], "year": row["year"], "stars": set()}
    with open(f"{directory}/stars.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["person_id"] in people and row["movie_id"] in movies:
                people[row["person_id"]]["movies"].add(row["movie_id"])
                movies[row["movie_id"]]["stars"].add(row["person_id"])

def neighbors_for_person(person_id):
    return {(p, m) for m in people[person_id]["movies"] for p in movies[m]["stars"]}

def shortest_path(source, target):
    if source == target: return []
    frontier = QueueFrontier()
    frontier.add(Node(source, None, None))
    explored = set()
    while not frontier.empty():
        node = frontier.remove()
        if node.state == target:
            path = []
            while node.parent is not None:
                path.append((node.action, node.state))
                node = node.parent
            return list(reversed(path))
        explored.add(node.state)
        for person, movie in neighbors_for_person(node.state):
            if person not in explored and not frontier.contains_state(person):
                frontier.add(Node(person, node, movie))
    return None

def person_id_for_name(name):
    ids = names.get(name.lower(), set())
    if not ids: return None
    if len(ids) == 1: return next(iter(ids))
    print(f"Multiple matches for {name}:")
    for pid in sorted(ids): print(f"ID: {pid}, Name: {people[pid]['name']}, Birth: {people[pid]['birth']}")
    return input("Person ID: ").strip()

def main():
    if len(sys.argv) != 2: sys.exit("Usage: python degrees.py [directory]")
    load_data(sys.argv[1])
    source = person_id_for_name(input("Name: "))
    if source not in people: sys.exit("Person not found.")
    target = person_id_for_name(input("Name: "))
    if target not in people: sys.exit("Person not found.")
    path = shortest_path(source, target)
    if path is None: print("Not connected.")
    else:
        print(f"{len(path)} degrees of separation.")
        for i, (movie, person) in enumerate(path, 1):
            print(f"{i}: {people[person]['name']} starred in {movies[movie]['title']}")

if __name__ == "__main__": main()
