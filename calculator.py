"""简易计算器：支持 + - * / // ** % 六种运算，带输入校验。"""

OPERATORS = {"+", "-", "*", "/", "//", "**", "%"}


def ask(prompt):
    """读取一行输入；输入流结束时返回空串，避免程序崩溃。"""
    try:
        return input(prompt)
    except EOFError:
        print()
        return ""


def read_number(prompt):
    """读取一个数字；输入 q 或空行时返回 None，表示退出。"""
    while True:
        raw = ask(prompt).strip()
        if not raw or raw.lower() in ("q", "quit", "退出"):
            return None
        try:
            return float(raw)
        except ValueError:
            print("  × 请输入数字（q 退出）。")


def calculate(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b
    if op == "//":
        return a // b
    if op == "**":
        return a ** b
    if op == "%":
        return a % b
    raise ValueError(op)


def show(value):
    """整数形式的浮点结果去掉小数点，其余按自然精度显示。"""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return f"{value:g}"


def main():
    print("=== 简易计算器 ===")
    print("支持运算符: + - * / // ** %    （输入 q 退出）")
    while True:
        a = read_number("第一个数: ")
        if a is None:
            break
        op = None
        while True:
            text = ask("运算符: ").strip()
            if not text or text.lower() in ("q", "quit", "退出"):
                break
            if text in OPERATORS:
                op = text
                break
            print(f"  × 不支持的运算符「{text}」，请重新输入。")
        if op is None:
            break
        b = read_number("第二个数: ")
        if b is None:
            break
        if op in ("/", "//", "%") and b == 0:
            print("  × 除数不能为 0。")
            continue
        if op == "**" and a < 0 and not b.is_integer():
            print("  × 负数不能做非整数次幂。")
            continue
        try:
            result = calculate(a, op, b)
        except OverflowError:
            print("  × 数值太大，超出计算范围。")
            continue
        print(f"{show(a)} {op} {show(b)} = {show(result)}")
        if ask("继续计算？(y/n): ").strip().lower() not in ("y", "yes", "是"):
            break
    print("再见!")


if __name__ == "__main__":
    main()
