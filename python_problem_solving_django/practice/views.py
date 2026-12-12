from django.contrib import messages
from django.shortcuts import render
from .forms import ChallengeForm
from .solutions import strings, lists, dictionaries

CHALLENGES = {
    "reverse-string": {"category": "String Manipulation", "title": "Reverse a string", "description": "Return the characters in reverse order.", "example": "python", "hint": "Try slicing with [::-1].", "function": strings.reverse_string, "kind": "text"},
    "count-vowels": {"category": "String Manipulation", "title": "Count vowels", "description": "Count a, e, i, o and u in a sentence.", "example": "Hello World", "hint": "Loop through lowercase characters.", "function": strings.count_vowels, "kind": "text"},
    "palindrome": {"category": "String Manipulation", "title": "Palindrome check", "description": "Check whether text reads the same forward and backward.", "example": "Never odd or even", "hint": "Ignore spaces and punctuation.", "function": strings.is_palindrome, "kind": "text"},
    "sentence-case": {"category": "String Manipulation", "title": "Sentence case", "description": "Make the first character uppercase and the rest lowercase.", "example": "hELLO PYTHON", "hint": "Use the string capitalize method.", "function": strings.sentence_case, "kind": "text"},
    "word-frequency": {"category": "String Manipulation", "title": "Word frequency", "description": "Count how many times each word appears.", "example": "Python is easy and Python is fun", "hint": "Use a dictionary and get().", "function": strings.word_frequency, "kind": "text"},
    "largest-smallest": {"category": "List Operations", "title": "Largest and smallest", "description": "Find the largest and smallest numbers in a list.", "example": "8, 2, 10, 4", "hint": "Start both values with the first number.", "function": lists.largest_smallest, "kind": "numbers"},
    "remove-duplicates": {"category": "List Operations", "title": "Remove duplicates", "description": "Keep only the first occurrence of each value.", "example": "1, 2, 2, 3, 1", "hint": "Create a new list and check before appending.", "function": lists.remove_duplicates, "kind": "numbers"},
    "bubble-sort": {"category": "List Operations", "title": "Bubble sort", "description": "Sort numbers without using sort() or sorted().", "example": "5, 1, 4, 2", "hint": "Compare neighbouring values and swap them.", "function": lists.bubble_sort, "kind": "numbers"},
    "common-elements": {"category": "List Operations", "title": "Common elements", "description": "Find values present in both lists.", "example": "1, 2, 3 | 2, 3, 4", "hint": "Separate two lists with a | character.", "function": lists.common_elements, "kind": "two-lists"},
    "even-odd": {"category": "List Operations", "title": "Count even and odd", "description": "Count even and odd numbers.", "example": "1, 2, 3, 4, 6", "hint": "Use number % 2.", "function": lists.count_even_odd, "kind": "numbers"},
    "character-frequency": {"category": "Dictionary Problems", "title": "Character frequency", "description": "Count each character in the text (spaces ignored).", "example": "apple", "hint": "Use a dictionary to store counts.", "function": dictionaries.character_frequency, "kind": "text"},
    "merge-dictionaries": {"category": "Dictionary Problems", "title": "Merge dictionaries", "description": "Merge two dictionaries. Input each as key:value pairs.", "example": "a:1,b:2 | b:3,c:4", "hint": "The second dictionary replaces duplicate keys.", "function": dictionaries.merge_dictionaries, "kind": "two-dicts"},
    "maximum-key": {"category": "Dictionary Problems", "title": "Key with maximum value", "description": "Find the key that has the highest numeric value.", "example": "Asha:80,Ravi:95,Neha:88", "hint": "Use max(dictionary, key=dictionary.get).", "function": dictionaries.maximum_value_key, "kind": "pairs"},
    "student-average": {"category": "Dictionary Problems", "title": "Student marks average", "description": "Create a marks dictionary and calculate the class average.", "example": "Asha:80,Ravi:90,Neha:70", "hint": "Split each pair using a colon.", "function": dictionaries.student_average, "kind": "pairs"},
    "group-category": {"category": "Dictionary Problems", "title": "Group by category", "description": "Group item names under their category.", "example": "Apple:Fruit,Carrot:Vegetable,Mango:Fruit", "hint": "Use setdefault(category, []).", "function": dictionaries.group_by_category, "kind": "pairs"},
}

def run_challenge(challenge, raw_input):
    kind = challenge["kind"]
    if kind == "text":
        return challenge["function"](raw_input)
    if kind == "numbers":
        return challenge["function"](lists.parse_number_list(raw_input))
    if kind == "two-lists":
        parts = raw_input.split("|")
        if len(parts) != 2:
            raise ValueError("Enter two lists separated by |, for example: 1,2,3 | 2,3,4.")
        return challenge["function"](lists.parse_number_list(parts[0]), lists.parse_number_list(parts[1]))
    if kind == "two-dicts":
        parts = raw_input.split("|")
        if len(parts) != 2:
            raise ValueError("Enter two dictionaries separated by |, e.g. a:1,b:2 | b:3.")
        return challenge["function"](parse_pairs(parts[0]), parse_pairs(parts[1]))
    if kind == "pairs":
        if challenge["title"] == "Key with maximum value":
            data = parse_pairs(raw_input, numeric=True)
            return challenge["function"](data)
        return challenge["function"](raw_input)
    return None

def parse_pairs(text, numeric=False):
    result = {}
    try:
        for pair in text.split(","):
            key, value = pair.split(":")
            key = key.strip()
            if not key:
                raise ValueError
            result[key] = float(value.strip()) if numeric else value.strip()
    except ValueError as error:
        raise ValueError("Use comma-separated key:value pairs, e.g. Asha:80,Ravi:90.") from error
    if not result:
        raise ValueError("Please enter at least one key:value pair.")
    return result

def home(request):
    grouped = {}
    for slug, challenge in CHALLENGES.items():
        grouped.setdefault(challenge["category"], []).append({"slug": slug, **challenge})
    return render(request, "practice/home.html", {"grouped_challenges": grouped, "challenge_count": len(CHALLENGES)})

def challenge_detail(request, slug):
    challenge = CHALLENGES.get(slug)
    if challenge is None:
        messages.error(request, "Challenge not found.")
        return render(request, "practice/challenge.html", {"not_found": True})

    result = None
    form = ChallengeForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            result = run_challenge(challenge, form.cleaned_data["user_input"])
        except (ValueError, TypeError, ZeroDivisionError) as error:
            form.add_error("user_input", str(error))

    return render(request, "practice/challenge.html", {
        "challenge": challenge, "form": form, "result": result,
    })
