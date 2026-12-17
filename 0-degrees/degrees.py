"""Find the shortest chain of actors connecting two people."""
import csv
import sys
from collections import deque


class Node:
    def __init__(self, state, parent, action):
        self.state = state
        self.parent = parent
        self.action = action


class StackFrontier:
    def __init__(self):
        self.frontier = []

    def add(self, node):
        self.frontier.append(node)

    def contains_state(self, state):
        return any(node.state == state for node in self.frontier)

    def empty(self):
        return len(self.frontier) == 0

    def remove(self):
        if self.empty():
            raise Exception("empty frontier")
        return self.frontier.pop()


class QueueFrontier(StackFrontier):
    """FIFO frontier for breadth-first search."""
    def __init__(self):
        self.frontier = deque()

    def remove(self):
        if self.empty():
            raise Exception("empty frontier")
        return self.frontier.popleft()


names = {}
people = {}
movies = {}


def load_data(directory):
    """Load people, movies, and starring relationships from CSV files."""
    names.clear()
    people.clear()
    movies.clear()

    with open(f"{directory}/people.csv", encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            person_id = row["id"]
            people[person_id] = {
                "name": row["name"],
                "birth": row["birth"],
                "movies": set()
            }
            names.setdefault(row["name"].lower(), set()).add(person_id)

    with open(f"{directory}/movies.csv", encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            movies[row["id"]] = {
                "title": row["title"],
                "year": row["year"],
                "stars": set()
            }

    with open(f"{directory}/stars.csv", encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            person_id, movie_id = row["person_id"], row["movie_id"]
            if person_id in people and movie_id in movies:
                people[person_id]["movies"].add(movie_id)
                movies[movie_id]["stars"].add(person_id)


def neighbors_for_person(person_id):
    """Return all (co-star ID, movie ID) pairs for a person."""
    if person_id not in people:
        return set()
    return {
        (co_star_id, movie_id)
        for movie_id in people[person_id]["movies"]
        for co_star_id in movies[movie_id]["stars"]
    }


def shortest_path(source, target):
    """Return a shortest list of (movie_id, person_id) links, or None."""
    if source not in people or target not in people:
        return None
    if source == target:
        return []

    frontier = QueueFrontier()
    frontier.add(Node(source, None, None))
    discovered = {source}

    while not frontier.empty():
        node = frontier.remove()
        if node.state == target:
            path = []
            while node.parent is not None:
                path.append((node.action, node.state))
                node = node.parent
            return list(reversed(path))

        for person_id, movie_id in neighbors_for_person(node.state):
            if person_id not in discovered:
                discovered.add(person_id)
                frontier.add(Node(person_id, node, movie_id))

    return None


def person_id_for_name(name):
    """Resolve a person's name, prompting when multiple people match."""
    matching_ids = names.get(name.lower(), set())
    if not matching_ids:
        return None
    if len(matching_ids) == 1:
        return next(iter(matching_ids))

    print(f"Multiple matches for {name}:")
    for person_id in sorted(matching_ids):
        person = people[person_id]
        print(f"ID: {person_id}, Name: {person['name']}, Birth: {person['birth']}")

    while True:
        person_id = input("Person ID: ").strip()
        if person_id in matching_ids:
            return person_id
        print("Invalid ID. Please choose one of the IDs listed above.")


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python degrees.py [directory]")
    try:
        load_data(sys.argv[1])
    except (OSError, KeyError) as error:
        sys.exit(f"Could not load dataset: {error}")

    source = person_id_for_name(input("Name: ").strip())
    if source is None:
        sys.exit("Person not found.")
    target = person_id_for_name(input("Name: ").strip())
    if target is None:
        sys.exit("Person not found.")

    path = shortest_path(source, target)
    if path is None:
        print("Not connected.")
        return

    print(f"{len(path)} degrees of separation.")
    for i, (movie_id, person_id) in enumerate(path, 1):
        print(f"{i}: {people[person_id]['name']} starred in {movies[movie_id]['title']}")


if __name__ == "__main__":
    main()
