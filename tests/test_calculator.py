"""计算器单元测试；其中两个用例故意失败，用于生成 CI 失败日志。"""

import pytest

from src.calculator import add, average, divide, fibonacci, multiply, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(3, 4) == 12


def test_divide_normal():
    assert divide(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ValueError, match=" divisor "):
        divide(10, 0)


def test_average_empty():
    with pytest.raises(ValueError):
        average([])


def test_fibonacci():
    assert fibonacci(10) == 55
