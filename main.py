import tkinter as tk
from tkinter import ttk

brush_size = 4
def draw(event):
    canvas.create_oval(
        (event.x - brush_size / 2 , event.y  - brush_size / 2 , event.x + brush_size / 2 , event.y + brush_size  / 2) , 
        width = 2 , 
        fill = "black" , 
        outline = "black"
    )
def change_width(event):
    global brush_size
    if event.delta > 0:
        brush_size +=1
    else :
        brush_size -=1 
    brush_size = max(1 ,min(brush_size , 100))

# window
window = tk.Tk()
window.geometry("600x400")
window.title("Canvas")

# canvas
canvas = tk.Canvas(
    window , 
    bg = "white"
)

canvas.bind("<B1-Motion>" , draw)
canvas.bind("<MouseWheel>" , change_width)
canvas.pack(fill = "both" , expand = True)
# run

window.mainloop()


print("Thanks for you support!")
