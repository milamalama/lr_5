from лр5 import *
import pytest
def test_comp():
    assert comp(5, 6) == 180

def test_sover():
    assert sover(28) == True

def test_ravn_triangle ():
    assert ravn_triangle(10, 10, 10)

def test_p_triangle ():
    assert p_triangle(10, 5, 10) == 25

def test_discriminant():
    assert discriminant(10, 3, 6) == True



@pytest.fixture
def get_pr_num():
    pr_num = []
    for num in range(2, 20):
        is_prime = True
        for div in range(2, int(num ** 0.5) + 1):
            if num % div == 0:
                is_prime = False
                break
        if is_prime:
            pr_num.append(num)
    return pr_num

def test_stepen3(get_pr_num):
    pr_num = get_pr_num
    expected = [8, 27, 125, 343, 1331, 2197, 4913, 6859]
    assert stepen3(pr_num) == expected



def test_true():
    assert True

def test_false():
    assert False

def test_message():
    assert False, "Тест не сдан"

def test_pass():
    pass