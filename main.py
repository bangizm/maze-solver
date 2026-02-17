from graphics import Cell, Window, Line, Point


def main():
    win = Window(800, 600)
    #win.draw_line(Line(Point(50,50), Point(750,550)), fill_color="red")
    #win.draw_line(Line(Point(50,50), Point(50,550)), fill_color="grey")
    #win.draw_line(Line(Point(750,50), Point(750,550)), fill_color="blue")
    cell1 = Cell(win).draw(50, 50, 100, 100)
    cell2 = Cell(win).draw(150, 150, 200, 200)
    cell3 = Cell(win).draw(250, 250, 300, 300)
    win.wait_for_close()

main()

