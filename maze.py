from time import sleep
from graphics import Window, Cell, Line, Point

class Maze:
    def __init__(
            self,
            x1, y1, num_rows, num_cols,
            cell_size_x, cell_size_y,
            win: Window = None
    ):
        self.__x1, self.__y1 = x1, y1
        self.__num_rows, self.__num_cols = num_rows, num_cols
        self.__cell_size_x, self.__cell_size_y = cell_size_x, cell_size_y
        self.__win = win
        self.__cells: list[list[Cell]] = [[]] # [col][row]
        self.__create_cells()
        self.__break_entrance_and_exit()
    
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
        sleep(0.01)
    
    def __break_entrance_and_exit(self):
        # break entrance and exit
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)
        self.__cells[-1][-1].has_bottom_wall = False
        self.__draw_cell(self.__num_cols - 1, self.__num_rows - 1)