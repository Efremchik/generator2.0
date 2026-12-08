from generator import coordinate
from time import *
from random import *
import pickle
import struct

colour_all = ["красный", "оранжевый", "желтый", "зеленый", "голубой", "синий", "фиолетовый"]
obj_count = ["circle", "rectangle", "triangle"]
obj = {"circle":[[0, 0], 0],
       "rectangle":[[0, 0], [0, 0]],
       "triangle":[[0, 0], [0, 0], [0, 0]]}

class Object:
    def __init__(self, colour, figure, coordinates):
        self.colour = colour_all[randrange(len(colour_all))]
        n = randrange(3)
        self.type = n
        self.figure = list(obj.keys())[n]
        coord_square = coordinate(n)
        self.coordinates = coord_square[0]
        self.square = coord_square[1]
        self.perimeter = coord_square[2]

count = [10, 100, 500, 2500]

with open(f"/Users/konstantinefremov/Программирование/Архитектура вычислительных систем/Сортировка/time", "w") as file:
    None
for j in count:
    data = []
    for i in range(j):
        rex = Object(colour=0, figure=0, coordinates=0)
        data.append({"name": rex.figure,
                     "type": rex.type,
                     "coordinates": rex.coordinates,
                     "square": rex.square,
                     "perimeter": rex.perimeter,
                     "colour": colour_all.index(rex.colour)})

    with open(f"input_{j}.bin", "wb") as file:
        file.write(struct.pack("i", len(data)))
        for rex in data:
            file.write(struct.pack(
                "ii dd",
                rex["type"],
                rex["colour"],
                rex["square"],
                rex["perimeter"]))
            coords = []
            if rex["type"] == 0:
                coords = [
                    rex["coordinates"][0][0],
                    rex["coordinates"][0][1],
                    rex["coordinates"][1]]
            else:
                for point in rex["coordinates"]:
                    coords.extend(point)
            file.write(struct.pack("i", len(coords)))
            for value in coords:
                file.write(struct.pack("i", value))

    with open(f"input_{j}.bin", "rb") as file:
        # количество объектов
        count = struct.unpack("i", file.read(4))[0]
        data = []
        for i in range(count):
            # type, colour, square, perimeter
            type, colour, square, perimeter = struct.unpack(
                "ii dd",
                file.read(24))
            # количество чисел координат
            coord_count = struct.unpack(
                "i",
                file.read(4))[0]
            coords = []
            # сами координаты
            for i in range(coord_count):
                value = struct.unpack(
                    "i",
                    file.read(4))[0]
                coords.append(value)
            data.append({
                "type": list(obj.keys())[type],
                "colour": colour_all[colour],
                "square": square,
                "perimeter": perimeter,
                "coordinates": coords})
    for i in data:
        print(i)


    # with open(f"/Users/konstantinefremov/Программирование/Архитектура вычислительных систем/Сортировка/input_{j}", "wb+") as file:
    #     pickle.dump(data, file)
    #
    # with open(f"input_{j}", "rb") as file:
    #     lines = pickle.load(file) #[{'name': 'circle', 'coordinates': [[9, -8], 1], 'square': 28.274333882308138, 'perimeter': 18.84955592153876, 'colour': 'красный'}, ...]
    # with open(f"input_{j}", "rb") as file:
    #     lf = pickle.load(file)

    #логика сортировки
    #Работает на логике: #[{'name': 'circle', 'coordinates': [[9, -8], 1], 'square': 28.274333882308138, 'perimeter': 18.84955592153876, 'colour': 'красный'}, ...]
    # start = perf_counter()
    # n = len(lines)
    # for i in range(n - 1):
    #     for k in range(n - 1 - i):
    #         if lines[k]["square"] < lines[k+1]["square"]:
    #             lines[k], lines[k + 1] = lines[k + 1], lines[k]
    # end = perf_counter()
    # ms = (end - start) * 1000
    #
    #  #запись в output
    # with open(f"/Users/konstantinefremov/Программирование/Архитектура вычислительных систем/Сортировка/output_{j}", "w+") as file:
    #      file.write("Не сортированный: \n")
    #      for i in range(len(lf)):
    #         file.write(str(lf[i]) + "\n")
    # with open(f"/Users/konstantinefremov/Программирование/Архитектура вычислительных систем/Сортировка/output_{j}", "a+") as file:
    #     file.write("Сортированный: \n")
    #     for i in range(len(lines)):
    #         file.write(str(lines[i]) + "\n")
    #     file.write(f"Количество фигур: {j} \n")
    # with open(f"/Users/konstantinefremov/Программирование/Архитектура вычислительных систем/Сортировка/time", "a+") as file:
    #     file.write(f"Файл input_{j} отсортирован ({n} строк) за {ms:.3f} мс, Количество фигур: {j} \n") #время
    # print(f"Файл input_{j} отсортирован ({n} строк) за {ms:.3f} мс")