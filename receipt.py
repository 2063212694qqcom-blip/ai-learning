"""购物小票：录入商品，自动计算小计、满减折扣、合计与找零。"""

DISCOUNT_RULES = ((200, 0.8), (100, 0.9))  # 满 200 元打 8 折，满 100 元打 9 折


def ask(prompt):
    """读取一行输入；输入流结束时返回空串，避免程序崩溃。"""
    try:
        return input(prompt)
    except EOFError:
        print()
        return ""


def find_discount(subtotal):
    for threshold, rate in DISCOUNT_RULES:
        if subtotal >= threshold:
            return threshold, rate
    return None, 1.0


def main():
    print("=== 购物小票 ===")
    print('按「商品名 单价 数量」录入，如：苹果 5.5 2；输入空行结束。')
    items = []
    while True:
        line = ask("商品: ").strip()
        if not line:
            break
        parts = line.split()
        if len(parts) != 3:
            print("  × 格式应为：商品名 单价 数量")
            continue
        name, price_text, qty_text = parts
        try:
            price = float(price_text)
            qty = int(qty_text)
        except ValueError:
            print("  × 单价须是数字、数量须是整数。")
            continue
        if price < 0 or qty <= 0:
            print("  × 单价不能为负、数量必须大于 0。")
            continue
        items.append((name, price, qty))
    if not items:
        print("没有录入任何商品，退出。")
        return

    subtotal = sum(price * qty for _, price, qty in items)
    threshold, rate = find_discount(subtotal)
    discount = subtotal * (1 - rate)
    total = subtotal - discount

    print("-" * 34)
    print("购物小票  AI Learning 小店")
    print("-" * 34)
    for name, price, qty in items:
        print(f"  {name}: {price:.2f} x {qty} = {price * qty:.2f}")
    print("-" * 34)
    print(f"  小计: {subtotal:.2f}")
    if rate < 1:
        print(f"  折扣: 满{threshold:.0f}元打{rate * 10:.0f}折，优惠 {discount:.2f}")
    print(f"  合计: {total:.2f}")
    print("-" * 34)

    paid_text = ask("实收金额: ").strip()
    if not paid_text:
        print("  未输入实收金额，本次账单结束。")
        return
    try:
        paid = float(paid_text)
    except ValueError:
        print(f"  实收金额无效，应收 {total:.2f}。")
        return
    if paid < total:
        print(f"  金额不足，还差 {total - paid:.2f}。")
    else:
        print(f"  找零: {paid - total:.2f}")
    print("谢谢惠顾!")


if __name__ == "__main__":
    main()
