import tkinter as tk


class tk_tool:
    def __init__(self, tk_class, tk_parent, x:float=0, y:float=0, w:float=0, l:float=0,
                 text: str="", font: tuple=("TkDefaultFont", 14)):
        self.object = tk_class(tk_parent, text=text, font=font)
        self.object.place(relx=x, rely=y, relwidth=w, relheight=l)
    
    def recolor(self, new_color):
        self.object.config(bg=new_color)

    def rename(self, new_text):
        self.object.config(text=new_text)


class Button(tk_tool):
    def __init__(self, tk_parent, x:float=0, y:float=0, w:float=0, l:float=0, text:str="", font: tuple=("TkDefaultFont", 14)):
        super.__init__(tk.Button, tk_parent, x, y, w, l, text, font)

    def set_base_value(self):
        self.recolor("gray")

    


class Label(tk_tool):
    def __init__(self, tk_parent, sudoku_parent,  x:float=0, y:float=0, w:float=0, l:float=0, text: str="", font: tuple=("TkDefaultFont", 14)):
        self.object = tk.Label(tk_parent, text=text, font=font)
        self.object.place(relx=x, rely=y, relwidth=w, relheight=l)
    
        self.parent = sudoku_parent
        
    def take_parent_value(self):
        print(self.parent, self.parent.value)
        self.recolor("light green")
        self.rename(self.parent.value)
        self.object.config(fg="black")

    def void_label(self):
        self.recolor("light green")
        self.rename("")