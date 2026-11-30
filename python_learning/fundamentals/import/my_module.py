print("Importing from module")

test = 'string'

def findIndex(to_search, target):
    for i, value in enumerate(to_search):
        if value == target:
            return i
    return -1
