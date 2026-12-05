# BMI 计算器：输入体重和身高，算出 BMI 数值

# 输入体重（千克）和身高（米），转成小数
weight = float(input("请输入体重（千克）: "))
height = float(input("请输入身高（米）: "))

# BMI = 体重 ÷ 身高²，%.1f 表示保留 1 位小数
bmi = weight / height ** 2
print("你的 BMI = %.1f" % bmi)

# 参考范围：先自己对照，学完 if 就能让程序自动判断
print("参考: 偏瘦 <18.5 | 正常 18.5~23.9 | 超重 24~27.9 | 肥胖 >=28")
