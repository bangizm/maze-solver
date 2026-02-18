from time import sleep
from graphics import Window, Cell, Line, Point
import random

class Maze:
    def __init__(
            self,
            x1, y1, num_rows, num_cols,
            cell_size_x, cell_size_y,
            win: Window = None,
            seed = None
    ):
        self.__x1, self.__y1 = x1, y1
        self.__num_rows, self.__num_cols = num_rows, num_cols
        self.__cell_size_x, self.__cell_size_y = cell_size_x, cell_size_y
        self.__win = win
        self.__cells: list[list[Cell]] = [[]] # [col][row]
        self.__create_cells()
        self.__break_entrance_and_exit()
        if seed is not None:
            random.seed(seed)
        self.__break_walls_r(0, 0)
        self.__reset_cells_visited()
        self.solve()
    
    def __create_cells(self):
        self.__cells = [[Cell(self.__win) for _ in range(self.__num_rows)] for _ in range(self.__num_cols)]
        for col_idx in range(self.__num_cols):
            for row_idx in range(self.__num_rows):
                self.__draw_cell(col_idx, row_idx)

    def __draw_cell(self, col_idx, row_idx):
        # calc x, y of the cell based on col_idx, row_idx
        #print(f"Drawing cell at col_idx={col_idx}, row_idx={row_idx} <> {self.__cells[col_idx][row_idx]}")
        self.__cells[col_idx][row_idx].draw(
            self.__x1 + col_idx * self.__cell_size_x,
            self.__y1 + row_idx * self.__cell_size_y,
            self.__x1 + (col_idx + 1) * self.__cell_size_x,
            self.__y1 + (row_idx + 1) * self.__cell_size_y
        )
        # draw cell
        self.__animate()

    def __animate(self):
        if not self.__win:
            return
        self.__win.redraw()
        sleep(0.05)
    
    def __break_entrance_and_exit(self):
        # break entrance and exit
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)
        self.__cells[-1][-1].has_bottom_wall = False
        self.__draw_cell(self.__num_cols - 1, self.__num_rows - 1)
    
    def __break_walls_r(self, i, j):
        self.__cells[i][j].visited = True
        while True:
            # get unvisited neighbors
            neighbors = []
            if i > 0 and not self.__cells[i-1][j].visited:
                neighbors.append((i-1, j))
            if i < self.__num_cols - 1 and not self.__cells[i+1][j].visited:
                neighbors.append((i+1, j))
            if j > 0 and not self.__cells[i][j-1].visited:
                neighbors.append((i, j-1))
            if j < self.__num_rows - 1 and not self.__cells[i][j+1].visited:
                neighbors.append((i, j+1))
            
            if not neighbors:
                self.__draw_cell(i, j)
                return
            
            # pick a random neighbor
            next_i, next_j = random.choice(neighbors)
            
            # break wall between current cell and next cell
            if next_i == i - 1: # left neighbor
                self.__cells[i][j].has_left_wall = False
                self.__cells[next_i][next_j].has_right_wall = False
                self.__draw_cell(i, j)
                self.__draw_cell(next_i, next_j)
            elif next_i == i + 1: # right neighbor
                self.__cells[i][j].has_right_wall = False
                self.__cells[next_i][next_j].has_left_wall = False
                self.__draw_cell(i, j)
                self.__draw_cell(next_i, next_j)
            elif next_j == j - 1: # top neighbor
                self.__cells[i][j].has_top_wall = False
                self.__cells[next_i][next_j].has_bottom_wall = False
                self.__draw_cell(i, j)
                self.__draw_cell(next_i, next_j)
            elif next_j == j + 1: # bottom neighbor
                self.__cells[i][j].has_bottom_wall = False
                self.__cells[next_i][next_j].has_top_wall = False
                self.__draw_cell(i, j)
                self.__draw_cell(next_i, next_j)
            
            # recursively break walls for the next cell
            self.__break_walls_r(next_i, next_j)
    
    def __reset_cells_visited(self):
        for col_idx in range(self.__num_cols):
            for row_idx in range(self.__num_rows):
                self.__cells[col_idx][row_idx].visited = False
    
    def solve(self):
        return self.__solve_r(0, 0)
    
    def __solve_r(self, i, j):
        self.__cells[i][j].visited = True
        self.__animate()
        if i == self.__num_cols - 1 and j == self.__num_rows - 1:
            return True # found a solution, return True to indicate success
        
        # get unvisited neighbors that are connected (no wall in between)
        neighbors = []
        if i > 0 and not self.__cells[i-1][j].visited and not self.__cells[i][j].has_left_wall:
            neighbors.append((i-1, j))
        if i < self.__num_cols - 1 and not self.__cells[i+1][j].visited and not self.__cells[i][j].has_right_wall:
            neighbors.append((i+1, j))
        if j > 0 and not self.__cells[i][j-1].visited and not self.__cells[i][j].has_top_wall:
            neighbors.append((i, j-1))
        if j < self.__num_rows - 1 and not self.__cells[i][j+1].visited and not self.__cells[i][j].has_bottom_wall:
            neighbors.append((i, j+1))
        
        for next_i, next_j in neighbors:
            self.__cells[i][j].draw_move(self.__cells[next_i][next_j])
            result = self.__solve_r(next_i, next_j)
            if result is True:
                return True # found a solution in the recursive call, propagate success up the call stack
            self.__cells[i][j].draw_move(self.__cells[next_i][next_j], undo=True)
        
        # backtrack
        self.__animate()
        return False