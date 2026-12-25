def value(colors):
    encoding_colours = {"black": 0,
    "brown": 1,
    "red": 2,
    "orange": 3,
    "yellow": 4,
    "green": 5,
    "blue": 6,
    "violet": 7,
    "grey": 8,
    "white": 9}
    return int(str(encoding_colours[colors[0]])+str(encoding_colours[colors[1]]))