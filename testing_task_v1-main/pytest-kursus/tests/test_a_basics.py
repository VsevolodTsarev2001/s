import math
import pytest
from src.a_basics import (
    add, sub, mul, div, sum_list, is_even, factorial, reverse_string,
    is_palindrome, to_title_case, clamp, median, unique_letters, safe_int, nth_root
)

# A-OSA TESTID: Kirjuta teste, et leida vigased funktsioonid!
# Järgmised 2 testi on näited - kirjuta ülejäänud testid ise!

def test_add_basic():
    """Test liitmise funktsiooni."""
    assert add(2, 3) == 5
    assert add(0, 0) == 0
    assert add(-1, 1) == 0

def test_sub_basic():
    """Test lahutamise funktsiooni."""
    assert sub(10, 7) == 3
    assert sub(5, 3) == 2
    assert sub(0, 5) == -5

def test_mul_basic():
    """Testi korrutamise funktsiooni."""
    assert mul(4, 5) == 20
    assert mul(0, 10) == 0
    assert mul(-3, 3) == -9

def test_div_basic():
    """Testi jagamise funktsiooni."""
    assert div(10, 2) == 5
    assert div(9, 3) == 3
    try:
        div(5, 0)
    except ZeroDivisionError:
        pass
    else:
        assert False, "div ei tõsta ZeroDivisionError kui b == 0"

def test_sum_list_basic():
    """Testi loendi summa funktsiooni."""
    assert sum_list([1, 2, 3]) == 6
    assert sum_list([]) == 0
    assert sum_list([-1, 1]) == 0

def test_is_even_basic():
    """Testi paarisarvu kontrolli funktsiooni."""
    assert is_even(4) == True
    assert is_even(3) == False
    assert is_even(0) == True

def test_factorial_basic():
    """Testi faktoriaali funktsiooni."""
    assert factorial(0) == 1
    assert factorial(4) == 24
    assert factorial(5) 

def test_reverse_string_basic():
    """Testi sõne pööramise funktsiooni."""
    assert reverse_string("abc") == "cba"
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"

def test_is_palindrome_basic():
    """Testi palindroomi kontrolli funktsiooni."""
    assert is_palindrome("madam") == True
    assert is_palindrome("step on no pets") == True  
    assert is_palindrome("hello") == False

def test_to_title_case_basic():
    """Testi sõne pealkirjastamise funktsiooni."""
    assert to_title_case("hello world") == "Hello World"
    assert to_title_case("python") == "Python"
    assert to_title_case("") == ""

def test_clamp_basic():
    """Testi väärtuse piiramise funktsiooni."""
    assert clamp(5, 1, 10) == 5
    assert clamp(0, 1, 10) == 1
    assert clamp(15, 1, 10) == 10

def test_median_basic():
    """Testi mediaani leidmise funktsiooni."""
    assert median([3]) == 3
    assert median([1, 3, 2]) == 2
    assert median([1, 2, 3, 4]) == 2.5

def test_unique_letters_basic():
    """Testi unikaalsete tähtede leidmise funktsiooni."""
    assert unique_letters("aabbcc") == {'a', 'b', 'c'}
    assert unique_letters("AaBbCc") == {'a', 'b', 'c'}
    assert unique_letters("123") == set()

def test_safe_int_basic():
    """Testi turvalise int teisendamise funktsiooni."""
    assert safe_int("123") == 123
    assert safe_int("abc", default=0) == 0
    assert safe_int("5.5", default=None) is None

def test_nth_root_basic():
    """Testi n-juure leidmise funktsiooni."""
    assert nth_root(27, 3) == 3
    assert nth_root(16, 4) == 2
    

# TODO: Kirjuta ülejäänud testid ise!
# Vihje: mõned funktsioonid on vigased - sinu testid peaksid need leidma!
