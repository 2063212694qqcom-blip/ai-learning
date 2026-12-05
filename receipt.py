# 购物小票：依次录入 3 件商品，打印每件小计和最后的合计
# 只用第二章知识；满减折扣要用 if，学完第三章再加

# —— 第 1 件商品 ——
name1 = input("第1件商品名称: ")
price1 = float(input("第1件商品单价: "))
count1 = int(input("第1件商品数量: "))
money1 = price1 * count1
print("%s: %.2f x %d = %.2f" % (name1, price1, count1, money1))

# —— 第 2 件商品 ——
name2 = input("第2件商品名称: ")
price2 = float(input("第2件商品单价: "))
count2 = int(input("第2件商品数量: "))
money2 = price2 * count2
print("%s: %.2f x %d = %.2f" % (name2, price2, count2, money2))

# —— 第 3 件商品 ——
name3 = input("第3件商品名称: ")
price3 = float(input("第3件商品单价: "))
count3 = int(input("第3件商品数量: "))
money3 = price3 * count3
print("%s: %.2f x %d = %.2f" % (name3, price3, count3, money3))

# 合计 = 三件商品的金额相加
total = money1 + money2 + money3
print("------------------------------")
print("合计: %.2f" % total)
print("------------------------------")
