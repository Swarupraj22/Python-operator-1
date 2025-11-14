print("enter marks of 4 subjects")
math=int(input("enter the math subject marks: "))
english=int(input("enter the english subject marks: "))
science=int(input("enter the science subject marks: "))
health=int(input("enter the health subject marks: "))
total=math+english+science+health
print("total", total)
percentage=(total/400)*100
print("percentage=", percentage)