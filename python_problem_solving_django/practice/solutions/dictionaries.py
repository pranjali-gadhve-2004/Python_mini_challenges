def character_frequency(text):
    frequency = {}
    for character in text.lower():
        if character != " ":
            frequency[character] = frequency.get(character, 0) + 1
    return frequency


def merge_dictionaries(first_dict, second_dict):
    """Values from the second dictionary replace duplicate keys."""
    merged = first_dict.copy()
    merged.update(second_dict)
    return merged


def maximum_value_key(data):
    if not data:
        raise ValueError("Dictionary cannot be empty.")
    return max(data, key=data.get)


def student_average(text):
    """Read marks as comma-separated Name:Marks pairs."""
    marks = {}
    try:
        for entry in text.split(","):
            name, score = entry.split(":")
            name = name.strip()
            score = float(score.strip())
            if not name or score < 0 or score > 100:
                raise ValueError
            marks[name] = score
    except ValueError as error:
        raise ValueError("Use Name:Marks pairs, e.g. Asha:80,Ravi:90 (marks 0-100).") from error

    if not marks:
        raise ValueError("Enter at least one student's marks.")
    average = sum(marks.values()) / len(marks)
    return {"Marks": marks, "Average": round(average, 2)}


def group_by_category(text):
    """Read comma-separated Item:Category pairs and group item names."""
    grouped = {}
    try:
        for entry in text.split(","):
            item, category = entry.split(":")
            item = item.strip()
            category = category.strip()
            if not item or not category:
                raise ValueError
            grouped.setdefault(category, []).append(item)
    except ValueError as error:
        raise ValueError("Use Item:Category pairs, e.g. Apple:Fruit,Carrot:Vegetable.") from error
    return grouped
