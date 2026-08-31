from tkinter import *
from tkinter import ttk, filedialog, simpledialog
from tkinter.colorchooser import askcolor
from PIL import Image, ImageTk
import os


def main():
    root = Tk()
    Whiteboard(root)
    root.mainloop()


class Whiteboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Whiteboard Pro+")
        self.root.geometry("1200x650")
        self.root.config(bg="#f2f3f5")
        self.root.resizable(False, False)

        # ===== Variables =====
        self.color = "black"
        self.brush_size = DoubleVar(value=3)

        self.current_x = 0
        self.current_y = 0

        self.tool = "pen"  # pen, rect, oval, line, text

        self.start_x = None
        self.start_y = None

        self.drawn_items = []

        # ===== Canvas =====
        self.canvas = Canvas(self.root,width=950,height=580,bg="white",cursor="cross")
        self.canvas.place(x=200, y=20)

        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<B1-Motion>", self.draw)
        self.canvas.bind("<ButtonRelease-1>", self.release)

        # ===== Brush Slider =====
        ttk.Scale(self.root,from_=1,to=20,variable=self.brush_size,orient=HORIZONTAL).place(x=30, y=580)

        Label(self.root, text="Brush").place(x=30, y=550)

        # ===== Tools =====
        self.brush_img = PhotoImage(file="Image/brush.png")
        self.brush_btn = Button(self.root,image=self.brush_img,bg="#f2f3f5",bd=0,command=lambda:self.set_tool("pen")).place(x=30,y=45)
        
        self.eraser_img = PhotoImage(file="Image/eraser.png")
        self.eraser_btn = Button(self.root,image=self.eraser_img,bg="#f2f3f5",bd=0,command=lambda:self.eraser()).place(x=80,y=45)
        

        self.rect_img = PhotoImage(file="Image/rectangular.png")
        self.rect_btn = Button(self.root,image=self.rect_img,bg="#f2f3f5",bd=0,command=lambda:self.set_tool("rect")).place(x=30,y=80)
        
        self.oval_img = PhotoImage(file="Image/oval.png")
        self.oval_btn = Button(self.root,image=self.oval_img,bg="#f2f3f5",bd=0,command=lambda:self.set_tool("oval")).place(x=80,y=85)
        
        self.line_img = PhotoImage(file="Image/line.png")
        self.line_btn = Button(self.root,image=self.line_img,bg="#f2f3f5",bd=0,command=lambda:self.set_tool("line")).place(x=30,y=125)

        self.text_img = PhotoImage(file="Image/text.png")
        self.text_btn = Button(self.root,image=self.text_img,bg="#f2f3f5",bd=0,command=lambda:self.set_tool("text")).place(x=80,y=125)
        
        self.pick_color_img = PhotoImage(file="Image/eyedropper.png")
        self.pick_color_btn = Button(self.root,image=self.pick_color_img,bg="#f2f3f5",bd=0,command=lambda:self.pick_color()).place(x=30,y=165)

        self.undo_img = PhotoImage(file="Image/undo.png")
        self.undo_btn = Button(self.root,image=self.undo_img,bg="#f2f3f5",bd=0,command=lambda:self.undo()).place(x=80,y=165)

        self.clear_img = PhotoImage(file="Image/clear.png")
        self.clear_btn = Button(self.root,image=self.clear_img,bg="#f2f3f5",bd=0,command=lambda:self.clear()).place(x=30,y=205)
        

        # ===== Color Palette =====
        self.palette = Canvas(self.root, bg="#f2f3f5", width=40, height=300)
        self.palette.place(x=130, y=40)

        self.show_palette()

    # ================= TOOL SELECT =================
    def set_tool(self, tool):
        self.tool = tool

    # ================= MOUSE EVENTS =================
    def on_click(self, e):
        self.start_x = e.x
        self.start_y = e.y

        if self.tool == "pen":
            self.current_x = e.x
            self.current_y = e.y
        
        elif self.tool == "eraser":
            self.current_x = e.x
            self.current_y = e.y

        elif self.tool == "text":
            self.add_text(e)

    def draw(self, e):
        if self.tool == "pen":
            line = self.canvas.create_line(
                self.current_x,
                self.current_y,
                e.x,
                e.y,
                width=self.brush_size.get(),
                fill=self.color,
                capstyle=ROUND,
                smooth=True
            )
            self.drawn_items.append(line)
            self.current_x = e.x
            self.current_y = e.y

    def release(self, e):
        if self.tool == "rect":
            item = self.canvas.create_rectangle(
                self.start_x, self.start_y,
                e.x, e.y,
                width=self.brush_size.get(),
                outline=self.color
            )
            self.drawn_items.append(item)

        elif self.tool == "oval":
            item = self.canvas.create_oval(
                self.start_x, self.start_y,
                e.x, e.y,
                width=self.brush_size.get(),
                outline=self.color
            )
            self.drawn_items.append(item)

        elif self.tool == "line":
            item = self.canvas.create_line(
                self.start_x, self.start_y,
                e.x, e.y,
                width=self.brush_size.get(),
                fill=self.color
            )
            self.drawn_items.append(item)

    # ================= TEXT =================
    def add_text(self, e):
        text = simpledialog.askstring("Text", "Enter text:")
        if text:
            item = self.canvas.create_text(
                e.x, e.y,
                text=text,
                fill=self.color,
                font=("Arial", 20)
            )
            self.drawn_items.append(item)

    # ================= TOOLS =================
    def eraser(self):
        self.color = "white"
        self.tool = "pen"

    def pick_color(self):
        c = askcolor()[1]
        if c:
            self.color = c

    def undo(self):
        if self.drawn_items:
            self.canvas.delete(self.drawn_items.pop())

    def clear(self):
        self.canvas.delete("all")
        self.drawn_items.clear()

    # ================= PALETTE =================
    def show_palette(self):
        colors = [
            "black", "red", "green", "blue",
            "orange", "purple", "brown",
            "yellow", "pink", "gray"
        ]

        y = 10
        for c in colors:
            r = self.palette.create_rectangle(
                10, y, 30, y+20, fill=c
            )
            self.palette.tag_bind(
                r, "<Button-1>",
                lambda e, col=c: self.set_color(col)
            )
            y += 30

    def set_color(self, c):
        self.color = c


if __name__ == "__main__":
    main()
