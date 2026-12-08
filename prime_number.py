for num in range(2,101):
    flag=1
    for i in range(2, num):
        if num % i == 0:
            flag=0
            break
    if flag:
        print(num,end=" ")