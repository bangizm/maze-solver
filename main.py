from graphics import Cell, Window, Line, Point
from maze import Maze


def main():
    win = Window(800, 600)
    maze = Maze(
        x1=50, y1=50,
        num_rows=10, num_cols=10,
        cell_size_x=50, cell_size_y=50,
        win=win
    )
    #win.draw_line(Line(Point(50,50), Point(750,550)), fill_color="red")
    #win.draw_line(Line(Point(50,50), Point(50,550)), fill_color="grey")
    #cell1 = Cell(win).draw(50, 50, 100, 100)
    #cell1.has_bottom_wall = False
    #cell2 = Cell(win).draw(150, 150, 200, 200)
    #cell2.has_right_wall = False
    win.redraw()
    win.wait_for_close()

main()

