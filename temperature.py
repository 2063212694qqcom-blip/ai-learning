"""温度转换：摄氏度与华氏度互转，公式 F = C × 9/5 + 32。"""


def ask(prompt):
    """读取一行输入；输入流结束时返回空串，避免程序崩溃。"""
    try:
        return input(prompt)
    except EOFError:
        print()
        return ""


def read_temperature(prompt):
    """读取温度值（允许带 C/F、°、度 后缀）；q 或空行返回 None。"""
    while True:
        raw = ask(prompt).strip().rstrip("cCfF°度 ").strip()
        if not raw or raw.lower() in ("q", "quit", "退出"):
            return None
        try:
            return float(raw)
        except ValueError:
            print("  × 请输入数字温度。")


def main():
    print("=== 温度转换器 ===")
    print("1: 摄氏 → 华氏    2: 华氏 → 摄氏    （q 退出）")
    while True:
        choice = ask("请选择方向 [1/2]: ").strip()
        if not choice or choice.lower() in ("q", "quit", "退出"):
            break
        if choice == "1":
            c = read_temperature("请输入温度（摄氏度）: ")
            if c is None:
                break
            print(f"{c:g} °C = {c * 9 / 5 + 32:.2f} °F")
        elif choice == "2":
            f = read_temperature("请输入温度（华氏度）: ")
            if f is None:
                break
            print(f"{f:g} °F = {(f - 32) * 5 / 9:.2f} °C")
        else:
            print("  × 请输入 1 或 2。")
            continue
        if ask("继续转换？(y/n): ").strip().lower() not in ("y", "yes", "是"):
            break
    print("再见!")


if __name__ == "__main__":
    main()
