a=int(input("enter the amount"))
print(a)
if (a>=10000):
     print("20% discount")
     d=a*20/100
     print(d)
     print(a-d)
elif(5000<a<10000):
     print("10% discount")
     d=a*10/100
     print(d)
     print(a-d)
elif(2000<a<5000):
     print("10% discount")
     d=a*5/100
     print("Discount:",d)
     print("Final Price:",a-d)

else:
      print("no discount")
 
