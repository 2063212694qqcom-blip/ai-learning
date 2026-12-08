#for嵌套循环
for i in range(1,10):
    for j in range(1,i+1):
        print(f"{i}x{j}={i*j}", end="\t ")
    print()

#while嵌套循环
i = 1
while i < 10:
    j = 1
    while j <= i:
        print(f"{i}x{j}={i*j}", end="\t ")
        j += 1
    print()
    i += 1