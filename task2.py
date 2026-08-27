def get_cats_info(path):
    cats = []
    try:
        with open(path, "r", encoding= "utf-8") as file:
            for line in file:
                line = line.strip()
                id, name, age = line.split(",")
                cats.append({"id": id, "name": name, "age": age})
            return cats
    except FileNotFoundError:
        return 0, 0

print(get_cats_info("cats_file.txt"))