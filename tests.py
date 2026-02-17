import unittest
from main import main
from maze import Maze

class Tests(unittest.TestCase):
    def test_maze_create_cells(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(
            len(m1._Maze__cells),
            num_cols,
        )
        self.assertEqual(
            len(m1._Maze__cells[0]),
            num_rows,
        )

    def test_maze_create_cells_2(self):
        num_cols = 6
        num_rows = 5
        m1 = Maze(0, 0, num_rows, num_cols, 6, 5)
        for col_idx in range(num_cols):
            for row_idx in range(num_rows):
                self.assertIsNotNone(m1._Maze__cells[col_idx][row_idx])

if __name__ == "__main__":
    unittest.main()