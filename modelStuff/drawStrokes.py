import tkinter as tk
import tksvg
import random
import math
import re
from svgelements import SVG, Path, Matrix, Point, CubicBezier


#path = "modelStuff//kanji//0f9a8.svg"
path = "modelStuff//kanji//0f9ab.svg"

# with open(path, "r", encoding="utf-8") as file:
#     print(file.read())


root = tk.Tk()
root.title("test")
root.geometry("1200x1200")


canvasList = []
imageList = []

def perform_random_rotation(element):
    if random.randint(0, 10) % 2 == 0:
        element.reify()
        amount = random.uniform(1,8)
        if random.randint(0,1) == 1:
            amount = -amount
        element *= Matrix(f"rotate({(360-amount)%360})")

def perform_random_translation(element):
    if random.randint(0, 10) % 2 == 0:
        element.reify()
        amount = random.uniform(0.5,2)
        amount1 = random.uniform(0.5,2)
        if random.randint(0,1) == 1:
            amount = -amount
        if random.randint(0, 1) == 1:
            amount1 = -amount1
        element *= Matrix(f"translate({amount}, {amount1})")


def perform_random_length(element):
    if random.randint(0, 10) % 2 == 0:
        element.reify()
        width = element.stroke_width
        start = element.point(0)
        end = element.point(1)
        amount = round(random.uniform(0.5, 1.5), 2)
        angle = math.degrees(math.atan2(end.y - start.y, end.x - start.x))
        element *= Matrix(f"rotate({angle}, {start.x}, {start.y}) "
                          f"scale({amount}, 1, {start.x}, {start.y}) "
                          f"rotate({-angle}, {start.x}, {start.y})")
        element.reify()
        element.stroke_width = width

    return

def perform_random_squiggle(element):
    if random.randint(0, 10) % 2 == 0:
        ran_y = random.uniform(0, 7)
        if random.randint(0,1) == 1:
            ran_y = -ran_y
        y_offset = Point(0, ran_y)

        ran_x = random.uniform(0, 7)
        if random.randint(0,1) == 1:
            ran_x = -ran_x
        x_offset = Point(ran_x, 0)

        for seg in element:
            if isinstance(seg, CubicBezier):
                if abs(seg.start.y - seg.end.y) <= 3:
                    seg.control2 += y_offset
                    seg.control1 += y_offset
                else:
                    seg.control2 += x_offset
                    seg.control1 += x_offset

count = 0

for j in range(6):
    for i in range(4):
        svg = SVG.parse(path)
        for element in svg.elements():
            if isinstance(element, Path):
                if count <= 5: #"cleaner"
                    perform_random_rotation(element)
                    perform_random_translation(element)

                elif count <= 10: #"measy"
                    perform_random_rotation(element)
                    perform_random_translation(element)
                    perform_random_squiggle(element)

                elif count <= 20: #"horrible"
                    perform_random_rotation(element)
                    perform_random_length(element)
                    perform_random_translation(element)
                    perform_random_squiggle(element)
        count += 1
        imageList.append(tksvg.SvgImage(master=root, data=svg.string_xml(), scale=2))
        canvasList.append(tk.Canvas(root, width=400, height=400, background="gray75"))
        canvasList[-1].create_image(0, 0, image=imageList[-1], anchor="nw")
        canvasList[-1].grid(row=i, column=j)

svg = SVG.parse(path)
image = tksvg.SvgImage(master=root, data=svg.string_xml(), scale=2)
canvas = tk.Canvas(root, width=400, height=400, background="gray75")
canvas.create_image(0, 0, image=image, anchor="nw")
canvas.grid(row=0, column=6)

root.mainloop()
