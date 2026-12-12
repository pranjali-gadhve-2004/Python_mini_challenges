# Python Problem-Solving Practice Portal

## Objective
A beginner-friendly Django web application for practicing Python string, list and dictionary problems. It demonstrates Python problem-solving, input validation, clean functions, Django MVT architecture and documentation.

## Features
- 15 practice challenges: 5 string, 5 list and 5 dictionary exercises.
- Enter inputs through HTML forms and view results in the browser.
- Solutions use clear Python functions and beginner-friendly logic.
- Handles empty input, invalid numbers and malformed data.
- Responsive HTML/CSS interface.
- Includes a challenge guide, sample inputs/outputs and automated tests.

## Technologies
- Python 3.10+
- Django 5.x / 6.x compatible
- HTML5 and CSS3
- SQLite (Django default database; this practice portal does not need to save submitted answers)

## MVT architecture
- **Model:** `practice/models.py` contains the `PracticeAttempt` model for optional attempt history.
- **View:** `practice/views.py` validates form input, calls the solution functions and prepares the result.
- **Template:** `practice/templates/practice/` contains the HTML pages.
- **URL:** `config/urls.py` and `practice/urls.py` route requests.

## Folder structure
```text
python_problem_solving_django/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── practice/
│   ├── solutions/
│   │   ├── strings.py
│   │   ├── lists.py
│   │   └── dictionaries.py
│   ├── templates/practice/
│   │   ├── base.html
│   │   ├── home.html
│   │   └── challenge.html
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
├── static/css/style.css
├── manage.py
├── requirements.txt
└── README.md
```

## Setup and run
```bash
python -m venv venv

# Windows
venv\\Scripts\\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/ in your browser.

## Challenge list
### String manipulation
1. Reverse a string
2. Count vowels
3. Check palindrome
4. Convert to sentence case
5. Count word frequency

### List operations
1. Find largest and smallest
2. Remove duplicates (preserve original order)
3. Bubble sort (without `sort()`)
4. Find common elements
5. Count even and odd numbers

### Dictionary problems
1. Character frequency
2. Merge two dictionaries
3. Find key with maximum value
4. Student marks and average
5. Group values by category

## Sample inputs and outputs
- Reverse string: input `python` → output `nohtyp`
- Vowels: input `Hello World` → output `3`
- Palindrome: input `madam` → output `Palindrome`
- Largest/smallest: input `8, 2, 10, 4` → output `Largest: 10, Smallest: 2`
- Even/odd: input `1, 2, 3, 4` → output `Even: 2, Odd: 2`
- Character frequency: input `apple` → output `{'a': 1, 'p': 2, 'l': 1, 'e': 1}`

## Validation and error handling
The forms reject missing required values and malformed comma-separated numbers. The views catch expected value errors and show readable feedback rather than exposing a traceback. Django's CSRF protection is enabled.

## Tests
```bash
python manage.py test
```

## Author
Prepared as a Python internship practice project. Add your name and contact details here before submitting.
