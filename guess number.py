import random
n=random.randint(1,100)
count=0
g=0
while g != n:
    g=int(input("请输入一个数: "))
    count += 1
    if g > n:
        print("猜大了")
    elif g < n:
        print("猜小了")
print(f"猜对了！共猜了 {count} 次")
