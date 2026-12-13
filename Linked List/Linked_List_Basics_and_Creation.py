
# Linked List
# 28th Aug 2026

# 1. Create the first node.
ll1 = {
    "data": 10,
    "link": None
}
print(ll1)


# 2. Add the second node.
ll1["link"] = {
    "data": 20,
    "link": None
}
print(ll1)


# 3. Add the third node.
ll1["link"]["link"] = {
    "data": 30,
    "link": None
}
print(ll1)


# 4. Add the fourth node.
ll1["link"]["link"]["link"] = {
    "data": 50,
    "link": None
}
print(ll1)


# Linked List:
# - It is a linear data structure.
# - A Linked List is a collection of nodes.
# - Each node has two parts:
#   1. Data part -> Actual data.
#   2. Link part -> Address/reference of the next node.
# - Traversing means visiting each node of a Linked List.
# - We should not move the starting pointer.
# - We use a temporary pointer to move forward.
#
# Node structure:
# node = {
#     "data": 10,
#     "link": None
# }
#
# Normal list:
# lst = [10, 20, 30, 40, 50]


# 5. Create a Linked List from a normal list.
def create_LL(lst):
    if not lst:
        return None

    LL = {
        "data": lst[0],
        "link": None
    }

    tmp = LL

    for i in range(1, len(lst)):
        new_node = {
            "data": lst[i],
            "link": None
        }

        tmp["link"] = new_node
        tmp = new_node

    return LL


lst = [10, 20, 30, 40, 50]
LL = create_LL(lst)
print(LL)


# 6. Count the number of nodes in a Linked List.
def count_nodes_LL(LL):
    count = 0
    tmp = LL

    while tmp is not None:
        count += 1
        tmp = tmp["link"]

    return count


LL = {
    "data": 10,
    "link": {
        "data": 20,
        "link": {
            "data": 30,
            "link": {
                "data": 40,
                "link": {
                    "data": 50,
                    "link": {
                        "data": 60,
                        "link": None
                    }
                }
            }
        }
    }
}

print(count_nodes_LL(LL))
