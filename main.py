from graphics import Cell, Window, Line, Point
from maze import Maze
import sys

def main():
    sys.setrecursionlimit(10_000)
    win = Window(800, 600)
    maze = Maze(
        x1=40, y1=30,
        num_rows=12, num_cols=16,
        cell_size_x=45, cell_size_y=45,
        win=win,
        seed=14
    )
    print("maze created...")
    win.redraw()
    if maze.solve():
        print("solution found!")
    else:
        print("no solution found...")
    #win.draw_line(Line(Point(50,50), Point(750,550)), fill_color="red")
    #win.draw_line(Line(Point(50,50), Point(50,550)), fill_color="grey")
    #cell1 = Cell(win).draw(50, 50, 100, 100)
    #cell1.has_bottom_wall = False
    #cell2 = Cell(win).draw(150, 150, 200, 200)
    #cell2.has_right_wall = False
    win.wait_for_close()

main()

