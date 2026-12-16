import sys, os, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "1-tictactoe"))
import tictactoe
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "3-minesweeper"))
import minesweeper
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "5-pagerank"))
import pagerank

class CoreTests(unittest.TestCase):
    def test_tictactoe(self):
        b=tictactoe.initial_state()
        self.assertEqual(tictactoe.player(b), tictactoe.X)
        self.assertEqual(len(tictactoe.actions(b)),9)
        b=tictactoe.result(b,(0,0))
        self.assertEqual(b[0][0],tictactoe.X)
    def test_sentence(self):
        s=minesweeper.Sentence({(0,0),(0,1)},2)
        self.assertEqual(s.known_mines(),{(0,0),(0,1)})
    def test_transition(self):
        corpus={"a":{"b"},"b":set()}
        m=pagerank.transition_model(corpus,"a",0.85)
        self.assertAlmostEqual(sum(m.values()),1)
        self.assertAlmostEqual(m["a"],0.075)
        self.assertAlmostEqual(m["b"],0.925)
if __name__=="__main__": unittest.main()
