import json

MEMORY_FILE = "/home/parivesh/sentinel/memory/memory.json"


def save_memory(key, value):

    try:
        with open(MEMORY_FILE, "r") as file:
            data = json.load(file)

    except:
        data = {}

    data[key] = value

    with open(MEMORY_FILE, "w") as file:
        json.dump(data, file, indent=4)


def get_memory(key):

    try:
        with open(MEMORY_FILE, "r") as file:
            data = json.load(file)

        return data.get(key, None)

    except:
        return None
