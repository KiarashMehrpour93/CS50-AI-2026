"""Regression tests for the independent CS50 AI project implementations."""
import csv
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
knights_logic = load_module("knights_logic", "2-knights/logic.py")
minesweeper = load_module("minesweeper_project", "3-minesweeper/minesweeper.py")
heredity = load_module("heredity_project", "4-heredity/heredity.py")
pagerank = load_module("pagerank_project", "5-pagerank/pagerank.py")
crossword = load_module("crossword_project", "6-crossword/crossword.py")
nim = load_module("nim_project", "8-nim/nim.py")
shopping = load_module("shopping_project", "7-shopping/shopping.py")
traffic = load_module("traffic_project", "9-traffic/traffic.py")
parser = load_module("parser_project", "10-parser/parser.py")
questions = load_module("questions_project", "11-questions/questions.py")

sys.path.insert(0, str(ROOT / "6-crossword"))
crossword_generate = load_module("crossword_generate_project", "6-crossword/generate.py")


class DegreesTests(unittest.TestCase):
    def test_sample_dataset_path(self):
        degrees.load_data(ROOT / "0-degrees" / "data" / "sample")
        path = degrees.shortest_path("1", "5")
        self.assertIsNotNone(path)
        self.assertEqual(len(path), 3)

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
        self.assertEqual(degrees.shortest_path("a", "c"), [("m1", "b"), ("m2", "c")])
        self.assertIsNone(degrees.shortest_path("a", "z"))
        self.assertEqual(degrees.shortest_path("a", "a"), [])


class TicTacToeTests(unittest.TestCase):
    def test_turn_and_terminal_move(self):
        board = tictactoe.initial_state()
        self.assertEqual(tictactoe.player(board), tictactoe.X)
        board = tictactoe.result(board, (0, 0))
        self.assertEqual(tictactoe.player(board), tictactoe.O)
        board = [["X", "X", "X"], ["O", "O", None], [None, None, None]]
        self.assertEqual(tictactoe.winner(board), "X")
        self.assertTrue(tictactoe.terminal(board))
        self.assertIsNone(tictactoe.minimax(board))


class KnightsTests(unittest.TestCase):
    def test_model_checking(self):
        a = knights_logic.Symbol("A")
        knowledge = knights_logic.Biconditional(a, knights_logic.Not(a))
        self.assertTrue(knights_logic.model_check(knowledge, a))
        self.assertTrue(knights_logic.model_check(
            knights_logic.And(), knights_logic.Or(a, knights_logic.Not(a))
        ))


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

    def test_board_matrix_matches_mine_set(self):
        game = minesweeper.Minesweeper(height=3, width=4, mines=2)
        self.assertEqual(len(game.board), 3)
        self.assertTrue(all(len(row) == 4 for row in game.board))
        for r in range(3):
            for c in range(4):
                self.assertEqual(game.board[r][c], (r, c) in game.mines)

    def test_sentence_detects_contradiction(self):
        sentence = minesweeper.Sentence({(0, 0)}, 1)
        with self.assertRaises(ValueError):
            sentence.mark_safe((0, 0))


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
    def test_committed_sample_puzzle(self):
        puzzle = crossword.Crossword(
            str(ROOT / "6-crossword" / "data" / "structure.txt"),
            str(ROOT / "6-crossword" / "data" / "words.txt")
        )
        assignment = crossword_generate.CrosswordCreator(puzzle).solve()
        self.assertIsNotNone(assignment)

    def test_variables_and_solver(self):
        with tempfile.TemporaryDirectory() as directory:
            structure = pathlib.Path(directory) / "structure.txt"
            words = pathlib.Path(directory) / "words.txt"
            structure.write_text("..\n..\n", encoding="utf-8")
            words.write_text("AB\nCD\nAC\nBD\n", encoding="utf-8")
            puzzle = crossword.Crossword(str(structure), str(words))
            self.assertEqual(len(puzzle.variables), 4)
            self.assertTrue(any(puzzle.neighbors(v) for v in puzzle.variables))
            creator = crossword_generate.CrosswordCreator(puzzle)
            assignment = creator.solve()
            self.assertIsNotNone(assignment)
            self.assertTrue(creator.assignment_complete(assignment))


class ShoppingTests(unittest.TestCase):
    def test_committed_sample_dataset(self):
        evidence, labels = shopping.load_data(ROOT / "7-shopping" / "data" / "sample.csv")
        self.assertEqual(len(evidence), 10)
        self.assertEqual(set(labels), {0, 1})

    def test_csv_loading_and_metrics(self):
        columns = [
            "Administrative", "Administrative_Duration", "Informational",
            "Informational_Duration", "ProductRelated", "ProductRelated_Duration",
            "BounceRates", "ExitRates", "PageValues", "SpecialDay", "Month",
            "OperatingSystems", "Browser", "Region", "TrafficType",
            "VisitorType", "Weekend", "Revenue"
        ]
        row = ["1", "2.5", "0", "0", "3", "4.5", "0.02", "0.04", "0", "0.0",
               "Feb", "1", "2", "3", "4", "Returning_Visitor", "TRUE", "FALSE"]
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "shopping.csv"
            with path.open("w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(columns)
                writer.writerow(row)
            evidence, labels = shopping.load_data(path)
            self.assertEqual(len(evidence), 1)
            self.assertEqual(labels, [0])
        self.assertEqual(shopping.evaluate([0, 1], [0, 1]), (1.0, 1.0))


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


class TrafficTests(unittest.TestCase):
    def test_image_loading(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as directory:
            for label in ("0", "1"):
                folder = pathlib.Path(directory) / label
                folder.mkdir()
                Image.new("RGB", (12, 12), (int(label) * 50, 20, 30)).save(folder / "sample.png")
            images, labels = traffic.load_data(directory)
            self.assertEqual(len(images), 2)
            self.assertEqual(images[0].shape, (30, 30, 3))
            self.assertEqual(set(labels), {0, 1})


class ParserTests(unittest.TestCase):
    def test_preprocess_and_parse(self):
        self.assertEqual(parser.preprocess("Holmes sat, in the armchair!"),
                         ["holmes", "sat", "in", "the", "armchair"])
        trees = parser.parse("Holmes sat in the armchair.")
        self.assertTrue(trees)
        self.assertTrue(parser.np_chunk(trees[0]))


class QuestionsTests(unittest.TestCase):
    def test_tokenization_and_ranking(self):
        self.assertEqual(questions.tokenize("The machine-learning system, and AI!"),
                         ["machine-learning", "system", "ai"])
        documents = {"first": ["alpha", "beta"], "second": ["alpha", "gamma"]}
        idfs = questions.compute_idfs(documents)
        self.assertEqual(questions.top_files({"beta"}, documents, idfs, 1), ["first"])
        sentences = {
            "alpha beta": ["alpha", "beta"],
            "alpha gamma": ["alpha", "gamma"],
        }
        sentence_idfs = questions.compute_idfs(sentences)
        self.assertEqual(
            questions.top_sentences({"beta"}, sentences, sentence_idfs, 1),
            ["alpha beta"]
        )
        self.assertEqual(
            set(questions.load_files(ROOT / "11-questions" / "corpus")),
            {"ai.txt", "ml.txt"}
        )


if __name__ == "__main__":
    unittest.main()
