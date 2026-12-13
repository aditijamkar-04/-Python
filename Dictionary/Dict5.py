
# 49. Convert String Values in Dictionary to Numeric Types

def convert_numeric(data):
    for d in data:
        for key in d:
            value = d[key]

            if value.isdigit() or (
                value.startswith("-") and value[1:].isdigit()
            ):
                d[key] = int(value)
            else:
                try:
                    d[key] = float(value)
                except ValueError:
                    pass

    print(data)


data = [
    {'x': '10', 'y': '20', 'z': '30'},
    {'p': '40', 'q': '50', 'r': '60'}
]

convert_numeric(data)


# 50. Clear List Values in a Dictionary

def clear_lists(d):
    for key in d:
        d[key] = []

    print(d)


d = {
    'C1': [10, 20, 30],
    'C2': [20, 30, 40],
    'C3': [12, 34]
}

clear_lists(d)
