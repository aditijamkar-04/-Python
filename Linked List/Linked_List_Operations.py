
# 1. Add a node at the beginning of a Linked List.
def adding_node_at_beginning(LL, node):
    new_node = {
        "data": node,
        "link": LL
    }

    return new_node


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

node = 1000
LL = adding_node_at_beginning(LL, node)
print(LL)


# 2. Add a node at the end of a Linked List.
def add_node_at_end(LL, node):
    new_node = {
        "data": node,
        "link": None
    }

    if LL is None:
        return new_node

    tmp = LL

    while tmp["link"] is not None:
        tmp = tmp["link"]

    tmp["link"] = new_node

    return LL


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

LL = add_node_at_end(LL, 2000)
print(LL)
