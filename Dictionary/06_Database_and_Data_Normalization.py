
# 1. Create a simple database using a dictionary.
database = {}

database[101] = ["mayur", "pune", 778999]
print(database)


# 2. Delete a record.
del database[101]
print(database)


# 3. Insert, delete and update database records.
database = {}


def insert_record(sid, record):
    database[sid] = record
    return database


def delete_record(sid):
    if sid in database:
        del database[sid]

    return database


def update_record(sid, index, var):
    if sid in database:
        database[sid][index] = var

    return database


# Insert records.
print(insert_record(101, ["mayur", "pune", 778999]))
print(insert_record(102, ["xyz", "pune", 778899]))
print(insert_record(103, ["abc", "pune", 778899]))


# Delete a record.
print(delete_record(103))


# Update a record.
print(update_record(101, 0, "mmm"))


# 4. Split a string containing subjects into a list.
dict1 = {
    "sub": "maths,eng,phy"
}

dict1.clear()
print(dict1)


dict2 = {
    "sub": "maths,eng,phy"
}

lst = dict2["sub"].split(",")
print(lst)


# 5. Convert subject values into a dictionary.
new_dict = {
    "subject1": lst[0],
    "subject2": lst[1],
    "subject3": lst[2]
}

print(new_dict)


# 6. Student data containing multiple subjects.
data = [
    {"sid": 101, "name": "abc", "sub": "maths,phy,cs"},
    {"sid": 102, "name": "pqr", "sub": "hindi, marathi,sanskrit"}
]

print(data)


# 7. Example of data in first normal form (1NF).
d1 = [
    {"sid": 101, "name": "abc", "sub": "maths"},
    {"sid": 101, "name": "abc", "sub": "phy"},
    {"sid": 101, "name": "abc", "sub": "cs"}
]

print(d1)


# 8. Convert multiple subject values into separate records.
def first_normal_form(data):
    result = []

    for row in data:
        sub = row["sub"].split(",")

        for value in sub:
            result.append({
                "sid": row["sid"],
                "name": row["name"],
                "sub": value.strip()
            })

    return result


data = [
    {"sid": 101, "name": "abc", "sub": "maths,phy,cs"},
    {"sid": 102, "name": "pqr", "sub": "hindi, marathi,sanskrit"}
]

print(first_normal_form(data))


# 9. Display each row in the student data.
data = [
    {"sid": 101, "name": "abc", "sub": "maths,phy,cs"},
    {"sid": 102, "name": "pqr", "sub": "hindi, marathi,sanskrit"}
]

for row in data:
    print(row)


# 10. Display only subject values.
data = [
    {"sid": 101, "name": "abc", "sub": "maths,phy,cs"},
    {"sid": 102, "name": "pqr", "sub": "hindi, marathi,sanskrit"}
]

for row in data:
    print(row["sub"])


# 11. Convert a list of tuples into a dictionary.
# Input:
# data = [(12, "abc"), (20, "pqr"), (30, "xyz")]
#
# Output:
# {
#     12: "abc",
#     20: "pqr",
#     30: "xyz"
# }

def converting_list_to_dict(data):
    return dict(data)


data = [
    (12, "abc"),
    (20, "pqr"),
    (30, "xyz")
]

print(converting_list_to_dict(data))
