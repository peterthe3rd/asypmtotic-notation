def ontimesquare(n):
    iteration = 0
    for i in range(0,n):
        for j in range(0,n):
            print("*", end="")
            iteration += 1
        print("")
    print("the number of iterations is:", iteration)
ontimesquare(5)
ontimesquare(7)
ontimesquare(9)
print("with every increase in n, the number of iterations is squared")
