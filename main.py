from generator import coordinate
from time import *
from random import *
import pickle

colour_all = ["красный", "оранжевый", "желтый", "зеленый", "голубой", "синий", "фиолетовый"]
obj_count = ["circle", "rectangle", "triangle"]
obj = {"circle":[[0, 0], 0],
       "rectangle":[[0, 0], [0, 0]],
       "triangle":[[0, 0], [0, 0], [0, 0]]}

class Object:
    def __init__(self, colour, figure, coordinates):
        self.colour = colour_all[randrange(len(colour_all))]
        n = randrange(3)
        self.figure = list(obj.keys())[n]
        coord_square = coordinate(obj[self.figure], n)
        self.coordinates = coord_square[0]
        self.square = coord_square[1]
        self.perimeter = coord_square[2]

count = [10, 100, 2500, 500]
def get_square(line):
    line = float(str(line.split(" | ")[2]).split(": ")[1])
    return line

for j in count:
    start = perf_counter()
    data = []
    for i in range(j):
        rex = Object(colour=0, figure=0, coordinates=0)
        data.append({"name": rex.figure,
                     "coordinates": rex.coordinates,
                     "square": rex.square,
                     "perimeter": rex.perimeter,
                     "colour": rex.colour})
    with open(f"/Users/konstantinefremov/Программирование/Архитектура вычислительных систем/Сортировка/input_{j}", "wb+") as file:
        pickle.dump(data, file)

    # with open(f"/Users/konstantinefremov/Программирование/Архитектура вычислительных систем/Сортировка/input_{j}", "r") as file:
    #     lines = file.readlines()
    # with open(f"/Users/konstantinefremov/Программирование/Архитектура вычислительных систем/Сортировка/input_{j}", "r") as file:
    #     lf = file.readlines()
    #
    # n = len(lines)
    # for i in range(n - 1):
    #     for k in range(n - 1 - i):
    #         if get_square(lines[k]) < get_square(lines[k + 1]):
    #             lines[k], lines[k + 1] = lines[k + 1], lines[k]
    #
    # with open(f"/Users/konstantinefremov/Программирование/Архитектура вычислительных систем/Сортировка/output_{j}", "w+") as file:
    #      file.write("Не сортированный: \n")
    #      file.writelines(lf)
    # with open(f"/Users/konstantinefremov/Программирование/Архитектура вычислительных систем/Сортировка/output_{j}", "a+") as file:
    #     file.write("\n")
    #     file.write("Сортированный: \n")
    #     file.writelines(lines)
    #     file.write("\n")
    #     file.write(f"Количество фигур: {j} \n")
    # end = perf_counter()
    # with open(f"/Users/konstantinefremov/Программирование/Архитектура вычислительных систем/Сортировка/output_{j}", "a+") as file:
    #     ms = (end - start) * 1000
    #     file.write(f"Время: {ms:.3f} мс")
    # print(f"Файл output_{j} отсортирован ({n} строк)")