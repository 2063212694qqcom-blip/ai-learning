"""成绩换算：批量换算为等级与 4.0 绩点，并统计平均分、最高最低分、及格率。"""

LEVELS = (
    (90, "A", "优秀", 4.0),
    (80, "B", "良好", 3.0),
    (70, "C", "中等", 2.0),
    (60, "D", "及格", 1.0),
    (0, "F", "不及格", 0.0),
)


def ask(prompt):
    """读取一行输入；输入流结束时返回空串，避免程序崩溃。"""
    try:
        return input(prompt)
    except EOFError:
        print()
        return ""


def convert(score):
    for low, letter, name, gpa in LEVELS:
        if score >= low:
            return letter, name, gpa


def main():
    print("=== 成绩换算 ===")
    print("标准: A ≥90 优秀 4.0 | B 80~89 良好 3.0 | C 70~79 中等 2.0 | D 60~69 及格 1.0 | F <60 不及格 0.0")
    raw = ask("请输入成绩（用空格或逗号分隔）: ").strip().replace(",", " ")
    scores = []
    for token in raw.split():
        try:
            value = float(token)
        except ValueError:
            print(f"  × 已忽略无效成绩: {token}")
            continue
        if not 0 <= value <= 100:
            print(f"  × 已忽略超出 0~100 的成绩: {token}")
            continue
        scores.append(value)
    if not scores:
        print("没有有效成绩，退出。")
        return
    print("-" * 34)
    for score in scores:
        letter, name, gpa = convert(score)
        print(f"  {score:g} 分 → {letter} {name}（绩点 {gpa:.1f}）")
    print("-" * 34)
    count = len(scores)
    passed = sum(1 for score in scores if score >= 60)
    print(
        f"共 {count} 门 | 平均 {sum(scores) / count:.1f} "
        f"| 最高 {max(scores):g} | 最低 {min(scores):g} "
        f"| 及格率 {passed / count * 100:.0f}%"
    )


if __name__ == "__main__":
    main()
