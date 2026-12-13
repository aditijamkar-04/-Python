
# 39. Store Dictionary Data in a JSON File

import json


def save_json(d):
    with open("data.json", "w") as file:
        json.dump(d, file, indent=4)

    print("Dictionary saved")


def read_json():
    with open("data.json", "r") as file:
        d = json.load(file)

    print(d)


d = {
    'students': [
        {'firstName': 'Nikki', 'lastName': 'Roysden'},
        {'firstName': 'Mervin', 'lastName': 'Friedland'}
    ],
    'teachers': [
        {'firstName': 'Amberly', 'lastName': 'Calico'}
    ]
}

save_json(d)
read_json()


# 40. Create Dictionary with Keys x, y, z and List Values

def create_dict():
    d = {
        'x': list(range(11, 21)),
        'y': list(range(21, 31)),
        'z': list(range(31, 41))
    }

    print(d)

    print(d['x'][4])
    print(d['y'][4])
    print(d['z'][4])


create_dict()


# 41. Drop Empty Items from Dictionary

def remove_empty(d):
    result = {}

    for key, value in d.items():
        if value is not None:
            result[key] = value

    print(result)


d = {
    'c1': 'Red',
    'c2': 'Green',
    'c3': None
}

remove_empty(d)


# 42. Filter Dictionary Based on Values Greater Than a Threshold

def filter_values(d):
    result = {}

    for key, value in d.items():
        if value > 170:
            result[key] = value

    print(result)


d = {
    'Cierra Vega': 175,
    'Alden Cantrell': 180,
    'Kierra Gentry': 165,
    'Pierre Cox': 190
}

filter_values(d)


# 43. Convert Multiple Lists to a Nested Dictionary

def create_nested(ids, names, marks):
    if not (len(ids) == len(names) == len(marks)):
        return "All lists must have equal lengths"

    result = []

    for i in range(len(ids)):
        d = {
            ids[i]: {
                names[i]: marks[i]
            }
        }

        result.append(d)

    print(result)


ids = ['S001', 'S002', 'S003', 'S004']

names = [
    'Adina Park',
    'Leyton Marsh',
    'Duncan Boyle',
    'Saim Richards'
]

marks = [85, 98, 89, 92]

create_nested(ids, names, marks)


# 44. Filter Students by Height and Weight

def filter_students(d):
    result = {}

    for name, data in d.items():
        height = data[0]
        weight = data[1]

        if height > 6 and weight >= 70:
            result[name] = data

    print(result)


d = {
    'Cierra Vega': (6.2, 70),
    'Alden Cantrell': (5.9, 65),
    'Kierra Gentry': (6.0, 68),
    'Pierre Cox': (5.8, 66)
}

filter_students(d)


# 45. Verify All Dictionary Values Are the Same

def check_same(d, number):
    for value in d.values():
        if value != number:
            print(False)
            return

    print(True)


d = {
    'Cierra Vega': 12,
    'Alden Cantrell': 12,
    'Kierra Gentry': 12,
    'Pierre Cox': 12
}

check_same(d, 12)
check_same(d, 10)


# 46. Group Key-Value Pairs into Dictionary of Lists

def group_data(data):
    result = {}

    for key, value in data:
        if key in result:
            result[key].append(value)
        else:
            result[key] = [value]

    print(result)


data = [
    ('yellow', 1),
    ('blue', 2),
    ('yellow', 3),
    ('blue', 4),
    ('red', 1)
]

group_data(data)


# 47. Split Dictionary of Lists into List of Dictionaries

def split_dict(d):
    result = []

    science = d['Science']
    language = d['Language']

    if len(science) != len(language):
        return "Lists must have equal lengths"

    for i in range(len(science)):
        temp = {}

        temp['Science'] = science[i]
        temp['Language'] = language[i]

        result.append(temp)

    print(result)


d = {
    'Science': [88, 89, 62, 95],
    'Language': [77, 78, 84, 80]
}

split_dict(d)


# 48. Remove Specified Dictionary from a List

def remove_dictionary(data, id_value):
    result = []

    for d in data:
        if d['id'] != id_value:
            result.append(d)

    print(result)


data = [
    {'id': '#FF0000', 'color': 'Red'},
    {'id': '#800000', 'color': 'Maroon'},
    {'id': '#FFFF00', 'color': 'Yellow'},
    {'id': '#808000', 'color': 'Olive'}
]

remove_dictionary(data, '#FF0000')
