#!/usr/bin/env python3
"""A simple calculator supporting +, -, *, /."""


def calculate(a: float, op: str, b: float) -> float:
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ZeroDivisionError("除数不能为 0")
        return a / b
    raise ValueError("仅支持运算符: + - * /")


def main() -> None:
    print("简单计算器（支持 + - * /）")
    try:
        a = float(input("请输入第一个数字: ").strip())
        op = input("请输入运算符 (+ - * /): ").strip()
        b = float(input("请输入第二个数字: ").strip())
        result = calculate(a, op, b)
        print(f"结果: {result}")
    except ValueError as exc:
        print(f"输入错误: {exc}")
    except ZeroDivisionError as exc:
        print(f"计算错误: {exc}")


if __name__ == "__main__":
    main()
