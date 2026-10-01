import tkinter as tk


class tkTool:
    """
    A simple class holding methods that are commonly used among the tool classes I use for tkinter.
    """
    def recolor(self, color: str):
        self.object.config(bg=color)

    def set_border(self, thickness: int):
        self.object.config(borderwidth=thickness)

    def delete(self):
        self.object.destroy()

    def set_font(self, font, font_size):
        self.object.config(font=(font, font_size))


class Frame(tkTool):
    """
    An object that holds a tkinter Frame object in the 'object' attribute and makes it easy to create and manipulate.
    """
    def __init__(self, parent, x: float=0, y: float=0, w: float=1, h: float=1, kwargs: dict={}):

        self.object = tk.Frame(parent, **kwargs)
        self.object.place(relx=x, rely=y, relwidth=w, relheight=h)

        self.children = []


class Label(tkTool):
    """
    An object that holds a tkinter Label object in the 'object' attribute and makes it easier to create and manipulate.
    """
    def __init__(self, parent, text: str, x: float=0, y: float=0, w: float=1, h: float=1, kwargs: dict={}):

        self.object = tk.Label(parent, text=text, **kwargs)
        self.object.place(relx=x, rely=y, relwidth=w, relheight=h)

    def retitle(self, new_text):
        self.object.config(text=new_text)

    def justify(self, direction: str):
        self.object.config(justify=direction)

    def anchor(self, direction: str):
        self.object.config(anchor=direction)

    def wrap_text(self, text_length: int):
        self.object.config(wraplength=text_length)

    def recolor_text(self, color: str):
        self.object.config(fg=color)


class Button(tkTool):
    """
    An object holding a tkinter Button object in the 'object' attribute. Makes it easier to create and manipulate.
    """
    def __init__(self, parent, text: str, x: float=0, y: float=0, w: float=1, h: float=1, kwargs: dict={}):
        self.object = tk.Button(parent, text=text, **kwargs)
        self.object.place(relx=x, rely=y, relwidth=w, relheight=h)

    def retitle(self, new_text):
        self.object.config(text=new_text)

    def justify(self, direction: str):
        self.object.config(justify=direction)

    def anchor(self, direction: str):
        self.object.config(anchor=direction)

    def assign_command(self, button_function):
        self.object.config(command=button_function)

    def recolor_text(self, color: str):
        self.object.config(fg=color)



class Entry(tkTool):
    """
    An object holding a tkitner Entry object in the object attribute. Makes it easier to create and manipulate.
    """
    def __init__(self, parent, text: str, x: float=0, y:float=0, w:float=1, h:float=1, kwargs: dict={}):
        self.value_holder = tk.StringVar()

        self.object = tk.Entry(parent, textvariable=self.value_holder, justify=tk.CENTER, **kwargs)
        self.object.place(relx=x, rely=y, relwidth=w, relheight=h)

        self.set_text(text)

    def set_text(self, new_text) -> None:
        self.value_holder.set(new_text)

    def get_text(self) -> str:
        object_text = self.value_holder.get()

        return object_text