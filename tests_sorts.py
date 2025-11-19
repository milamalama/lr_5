from sorts import *
import pytest
from random import *

@pytest.fixture
def s():
    s = []
    for i in range(10):
        s.append(randint(0, 100))
    return s

def test_bubble_sort(s):
    print("bubble sort")
    assert bubble_sort(s) == sorted(s)

def test_selection_sort(s):
    print("selection sort")
    assert selection_sort(s) == sorted(s)


def test_insertion_sort(s):
    print("insertion sort")
    assert insertion_sort(s) == sorted(s)

def test_merge_sort(s):
    print("merge sort")
    assert merge_sort(s) == sorted(s)