# 成绩统计：输入 3 门成绩，算出总分和平均分
# 只用第二章知识；等级（A/B/C）换算要用 if，学完第三章再补

# 输入 3 门成绩，转成小数
score1 = float(input("请输入第1门成绩: "))
score2 = float(input("请输入第2门成绩: "))
score3 = float(input("请输入第3门成绩: "))

# 总分和平均分
total = score1 + score2 + score3
average = total / 3

# %.1f 保留 1 位小数，两个占位符对应两个值
print("总分 = %.1f，平均分 = %.1f" % (total, average))
