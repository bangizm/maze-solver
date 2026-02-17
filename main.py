from graphics import Cell, Window, Line, Point


def main():
    win = Window(800, 600)
    #win.draw_line(Line(Point(50,50), Point(750,550)), fill_color="red")
    #win.draw_line(Line(Point(50,50), Point(50,550)), fill_color="grey")
    #win.draw_line(Line(Point(750,50), Point(750,550)), fill_color="blue")
    cell1 = Cell(win).draw(50, 50, 100, 100)
    cell1.has_bottom_wall = False
    cell2 = Cell(win).draw(150, 150, 200, 200)
    cell2.has_right_wall = False
    cell3 = Cell(win).draw(250, 250, 300, 300)
    cell3.has_top_wall = False
    cell1.draw_move(cell2)
    cell2.draw_move(cell3, undo=True)
    win.wait_for_close()
    win.redraw()

main()

