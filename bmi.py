"""BMI 计算器：按中国标准判定体型（偏瘦/正常/超重/肥胖）。"""


def ask(prompt):
    """读取一行输入；输入流结束时返回空串，避免程序崩溃。"""
    try:
        return input(prompt)
    except EOFError:
        print()
        return ""


def read_number(prompt, low, high, label):
    """读取范围内的数字；输入 q 或空行时返回 None，表示退出。"""
    while True:
        raw = ask(prompt).strip()
        if not raw or raw.lower() in ("q", "quit", "退出"):
            return None
        try:
            value = float(raw)
        except ValueError:
            print("  × 请输入数字。")
            continue
        if not low <= value <= high:
            print(f"  × {label}应在 {low} ~ {high} 之间，请重新输入。")
            continue
        return value


def classify(bmi):
    if bmi < 18.5:
        return "偏瘦"
    if bmi < 24:
        return "正常"
    if bmi < 28:
        return "超重"
    return "肥胖"


def main():
    print("=== BMI 计算器 ===")
    print("中国标准: 偏瘦 <18.5 | 正常 18.5~23.9 | 超重 24~27.9 | 肥胖 ≥28   （q 退出）")
    while True:
        weight = read_number("请输入体重（千克）: ", 0.1, 500, "体重")
        if weight is None:
            break
        height = read_number("请输入身高（米）: ", 0.3, 3.0, "身高")
        if height is None:
            break
        bmi = weight / height ** 2
        print(f"BMI = {weight:g} / {height:g}² = {bmi:.1f} → {classify(bmi)}")
        if ask("继续计算？(y/n): ").strip().lower() not in ("y", "yes", "是"):
            break
    print("再见!")


if __name__ == "__main__":
    main()
