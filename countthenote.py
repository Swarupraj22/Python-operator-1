amount=int(input("enter the amount: "))
note1=amount // 100
note2=(amount%100)//50
note3=((amount%100)%50)//10
print("100 rs note:",note1)
print("50 rs note:",note2)
print("10 rs note:",note3)
