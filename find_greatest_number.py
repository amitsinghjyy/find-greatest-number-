print("This program will find greatest number among your given numbers.")
try:
    print("please enter total numbers you want to enter :",end="")
    n=int(input())
    i=0
    j=0
    k=0

    num=[]

    while i<n:
        print(f"Enter your {i+1} number:",end="")
        num.append(int(input()))
        i+=1

    while j<n-1:

        if num[j]>num[j+1]:
            k=num[j]
            num[j]=num[j+1]
            num[j+1]=k
        elif num[j]<num[j+1]:
               
             h=0
                
        j+=1
    print(f"your given number are :{num}")    
    print(f"your greatest number is:{num[-1]}")
except ValueError:
    print("please enter valid number.")
    

finally:
    print("Thank you for using this program.")