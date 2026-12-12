from django.test import TestCase
from django.urls import reverse
from .solutions.strings import reverse_string, count_vowels, is_palindrome
from .solutions.lists import bubble_sort, remove_duplicates, count_even_odd
from .solutions.dictionaries import character_frequency, student_average

class SolutionTests(TestCase):
    def test_string_solutions(self):
        self.assertEqual(reverse_string("python"), "nohtyp")
        self.assertEqual(count_vowels("Hello World"), 3)
        self.assertTrue(is_palindrome("Never odd or even"))

    def test_list_solutions(self):
        self.assertEqual(bubble_sort([5, 1, 4]), [1, 4, 5])
        self.assertEqual(remove_duplicates([1, 2, 2, 3]), [1, 2, 3])
        self.assertEqual(count_even_odd([1, 2, 3, 4]), {"Even": 2, "Odd": 2})

    def test_dictionary_solutions(self):
        self.assertEqual(character_frequency("apple")["p"], 2)
        self.assertEqual(student_average("Asha:80,Ravi:100")["Average"], 90.0)

class PageTests(TestCase):
    def test_home_page(self):
        response = self.client.get(reverse("practice:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Python Problem-Solving")

    def test_challenge_post(self):
        response = self.client.post(reverse("practice:challenge", args=["reverse-string"]), {"user_input": "python"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "nohtyp")
