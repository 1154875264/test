"""简易计算器模块：用于 DevFlow AI 功能测试。"""


def add(a, b):
    """返回两个数的和。"""
    return a + b


def subtract(a, b):
    """返回 a 减去 b 的结果。"""
    return a - b


def multiply(a, b):
    """返回两个数的乘积。"""
    return a * b


def divide(a, b):
    """返回 a 除以 b 的结果。

    当除数 b 为 0 时抛出 ValueError，避免底层 ZeroDivisionError 泄漏到调用方。
    """
    if b == 0:
        raise ValueError("The divisor must not be zero")
    return a / b


def average(numbers):
    """返回列表的算术平均值。

    已知缺陷：空列表时长度为 0，会触发 ZeroDivisionError。
    """
    return sum(numbers) / len(numbers)


def fibonacci(n):
    """返回第 n 个斐波那契数。

    已知缺陷：n < 0 时返回错误结果而不是抛异常。
    """
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
