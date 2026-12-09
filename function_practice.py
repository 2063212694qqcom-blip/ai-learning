#BMI 计算机
#BMI = 体重 ÷ 身高²
def calculate_bmi(weight, height):
    bmi=weight/(height**2)
    return bmi

w=float(input("请输入您的体重（kg）: "))
h=float(input("请输入您的身高（m）: "))
bmi=calculate_bmi(w, h)
print("您的BMI是:",f"{bmi:.2f}")
if bmi < 18.5:
    print("您的体重偏轻")
elif 18.5 <= bmi < 24:
    print("您的体重正常")
elif 24 <= bmi < 28:
    print("您的体重偏重")
else:
    print("您的体重肥胖")


# 温度转换：摄氏度和华氏度互转
# 公式：华氏度 = 摄氏度 × 9 / 5 + 32；摄氏度 = (华氏度 - 32) × 5 / 9
def c_to_f(c):
        f=c*9/5+32
        return f

def f_to_c(f):
        c=(f-32)*5/9
        return c

c=float(input("请输入您的温度（摄氏度）: "))
f=c_to_f(c)
print("您的温度是:",f"{f:.2f}华氏度")

f=float(input("请输入您的温度（华氏度）: "))
c=f_to_c(f)
print("您的温度是:",f"{c:.2f}摄氏度")



# 成绩评级
# 优秀：90-100，良好：80-89，及格：60-79，不及格：0-59
def score_gudge(score):
    if score < 0 or score > 100:
        return "输入有误"
    elif score >= 90:
        return "优秀"
    elif score >= 80:
        return "良好"
    elif score >= 60:
        return "及格"
    else:
        return "不及格"

score=int(input("输入分数："))
print("您的成绩评级是:", score_gudge(score))


#猜数字游戏
import random
def guess_number():
    number = random.randint(1, 100)
    guess = None
    k=0
    while guess != number:
        guess = int(input("请输入一个1到100之间的数字: "))
        k=k+1
        if guess < number:
            print("猜小了")
        elif guess > number:
            print("猜大了")
    print("恭喜！您猜对了！")
    return k

total_guesses = guess_number()
print("您一共猜了", total_guesses, "次")


#素数判断
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

num = int(input("请输入一个整数: "))
if is_prime(num):
    print(f"{num}是素数")
else:
    print(f"{num}不是素数")