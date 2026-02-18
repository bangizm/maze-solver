from tkinter import Tk, BOTH, Canvas


class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

class Line:
    def __init__(self, point1, point2):
        self.point1, self.point2  = point1, point2

    def draw(self, tk_canvas: Canvas, fill_color: str = "black"):
        tk_canvas.create_line(self.point1.x, self.point1.y, self.point2.x, self.point2.y, fill=fill_color, width=2)

class Cell:
    def __init__(self, window = None):
        self.has_left_wall, self.has_right_wall = True, True
        self.has_top_wall, self.has_bottom_wall = True, True
        self.__x1, self.__x2 = -1, -1
        self.__y1, self.__y2 = -1, -1
        self.__win = window
        self.visited = False

    def draw(self, x1, y1, x2, y2):
        self.__x1, self.__y1, self.__x2, self.__y2 = x1, y1, x2, y2
        if not self.__win:
            return self
        self.__win.draw_line(Line(Point(x1,y1), Point(x1,y2)), fill_color="black" if self.has_left_wall else "white")
        self.__win.draw_line(Line(Point(x2,y1), Point(x2,y2)), fill_color="black" if self.has_right_wall else "white")
        self.__win.draw_line(Line(Point(x1,y1), Point(x2,y1)), fill_color="black" if self.has_top_wall else "white")
        self.__win.draw_line(Line(Point(x1,y2), Point(x2,y2)), fill_color="black" if self.has_bottom_wall else "white")
        return self
    
    def draw_move(self, to_cell, undo=False):
        line_color = "gray" if undo else "red"
        if not self.__win:
            return
        self.__win.draw_line(
            Line(
                Point((self.__x1 + self.__x2)/2, (self.__y1 + self.__y2)/2), 
                Point((to_cell.__x1 + to_cell.__x2)/2, (to_cell.__y1 + to_cell.__y2)/2)
            ),
            fill_color=line_color
        )

class Window:
    def __init__(self, width, height):
        self.__root = Tk()
        self.__root.title("Maze Solver")
        self.__root.geometry(f'{width}x{height}')
        self.__canvas = Canvas(self.__root, bg="white", height=height, width=width)
        self.__canvas.pack(fill=BOTH, expand=1)
        self.__running = False
        self.__root.protocol("WM_DELETE_WINDOW", self.close)

    def draw_line(self, line, fill_color="black"):
        line.draw(self.__canvas, fill_color)

    def redraw(self):
        self.__root.update_idletasks()
        self.__root.update()

    def wait_for_close(self):
        self.__running = True
        while self.__running:
            self.redraw()
        print("window closed...")

    def close(self):
        self.__running = False


def main():
    win = Window(800, 600)
    win.wait_for_close()

 
if __name__ == "__main__":
    main()
