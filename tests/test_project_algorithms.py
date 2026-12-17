"""Regression tests for the independent CS50 AI project implementations."""
import importlib.util
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_module(name, relative_path):
    path = ROOT / relative_path
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


degrees = load_module("degrees_project", "0-degrees/degrees.py")
tictactoe = load_module("tictactoe_project", "1-tictactoe/tictactoe.py")
minesweeper = load_module("minesweeper_project", "3-minesweeper/minesweeper.py")
heredity = load_module("heredity_project", "4-heredity/heredity.py")
pagerank = load_module("pagerank_project", "5-pagerank/pagerank.py")
nim = load_module("nim_project", "8-nim/nim.py")
logic = load_module("knights_logic", "2-knights/logic.py")
crossword = load_module("crossword_project", "6-crossword/crossword.py")
sys.path.insert(0, str(ROOT / "6-crossword"))
crossword_generate = load_module("crossword_generate_project", "6-crossword/generate.py")


class DegreesTests(unittest.TestCase):
    def test_shortest_path_and_unreachable(self):
        degrees.people.clear()
        degrees.movies.clear()
        degrees.people.update({
            "a": {"name": "A", "birth": "", "movies": {"m1"}},
            "b": {"name": "B", "birth": "", "movies": {"m1", "m2"}},
            "c": {"name": "C", "birth": "", "movies": {"m2"}},
            "z": {"name": "Z", "birth": "", "movies": set()},
        })
        degrees.movies.update({
            "m1": {"title": "One", "year": "", "stars": {"a", "b"}},
            "m2": {"title": "Two", "year": "", "stars": {"b", "c"}},
        })
        self.assertEqual(
            degrees.shortest_path("a", "c"),
            [("m1", "b"), ("m2", "c")]
        )
        self.assertIsNone(degrees.shortest_path("a", "z"))
        self.assertEqual(degrees.shortest_path("a", "a"), [])


class TicTacToeTests(unittest.TestCase):
    def test_turn_and_terminal_move(self):
        board = tictactoe.initial_state()
        self.assertEqual(tictactoe.player(board), tictactoe.X)
        board = tictactoe.result(board, (0, 0))
        self.assertEqual(tictactoe.player(board), tictactoe.O)
        board = [
            ["X", "X", "X"],
            ["O", "O", None],
            [None, None, None],
        ]
        self.assertEqual(tictactoe.winner(board), "X")
        self.assertTrue(tictactoe.terminal(board))
        self.assertIsNone(tictactoe.minimax(board))


class KnightsTests(unittest.TestCase):
    def test_model_checking(self):
        a = logic.Symbol("A")
        knowledge = logic.Biconditional(a, logic.Not(a))
        self.assertTrue(logic.model_check(knowledge, a))  # Contradictory knowledge entails every query.
        self.assertTrue(logic.model_check(logic.And(), logic.Or(a, logic.Not(a))))


class MinesweeperTests(unittest.TestCase):
    def test_sentence_inference(self):
        sentence = minesweeper.Sentence({(0, 0), (0, 1)}, 2)
        self.assertEqual(sentence.known_mines(), {(0, 0), (0, 1)})
        sentence.mark_mine((0, 0))
        self.assertEqual(sentence.cells, {(0, 1)})
        self.assertEqual(sentence.count, 1)

    def test_invalid_board(self):
        with self.assertRaises(ValueError):
            minesweeper.Minesweeper(height=2, width=2, mines=5)


class HeredityTests(unittest.TestCase):
    def test_probabilities_normalize(self):
        people = {
            "Parent": {"mother": None, "father": None, "trait": None},
            "Child": {"mother": "Parent", "father": None, "trait": False},
        }
        result = heredity.infer(people)
        for person in result.values():
            self.assertAlmostEqual(sum(person["gene"].values()), 1)
            self.assertAlmostEqual(sum(person["trait"].values()), 1)


class PageRankTests(unittest.TestCase):
    def test_dangling_page_and_self_link(self):
        corpus = {"a.html": {"a.html", "b.html"}, "b.html": set()}
        model = pagerank.transition_model(corpus, "b.html", 0.85)
        self.assertAlmostEqual(sum(model.values()), 1)
        ranks = pagerank.iterate_pagerank(corpus, 0.85)
        self.assertAlmostEqual(sum(ranks.values()), 1, places=3)
        self.assertEqual(set(ranks), set(corpus))


class CrosswordTests(unittest.TestCase):
    def test_variables_and_solver(self):
        with tempfile.TemporaryDirectory() as directory:
            structure = pathlib.Path(directory) / "structure.txt"
            words = pathlib.Path(directory) / "words.txt"
            structure.write_text("..\n..\n", encoding="utf-8")
            words.write_text("AB\nCD\nAC\nBD\n", encoding="utf-8")
            puzzle = crossword.Crossword(str(structure), str(words))
            self.assertEqual(len(puzzle.variables), 4)
            for variable in puzzle.variables:
                self.assertEqual(len(variable.cells), 2)
            self.assertTrue(any(puzzle.neighbors(v) for v in puzzle.variables))
            creator = crossword_generate.CrosswordCreator(puzzle)
            assignment = creator.solve()
            self.assertIsNotNone(assignment)
            self.assertTrue(creator.assignment_complete(assignment))


class NimTests(unittest.TestCase):
    def test_move_and_q_learning(self):
        game = nim.Nim(initial=[1])
        game.move((0, 1))
        self.assertEqual(game.winner, 0)
        with self.assertRaises(ValueError):
            game.move((0, 1))
        agent = nim.NimAI()
        agent.update([1], (0, 1), [0], -1)
        self.assertLess(agent.get_q_value([1], (0, 1)), 0)


if __name__ == "__main__":
    unittest.main()
