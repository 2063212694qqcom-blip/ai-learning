# 成绩评级
# 优秀：90-100，良好：80-89，及格：60-79，不及格：0-59
score=int(input("输入分数："))
if score < 0 or score > 100:
    print("输入有误")
elif score >= 90:
    print("优秀")
elif score >= 80:
    print("良好")
elif score >= 60:
    print("及格")
else:
    print("不及格")