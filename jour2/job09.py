# print(f"Les nombres pairs : ")
# for n in range(2, 30, 2):
#     print(f"{n}",end=" ")

# print(f"\n Les nombres impairs : ")

# for n in range(1, 30, 2):
#     print(f" {n}", end=" ")





# i=1
# while i<= 30:
#     print(f"le nombre   {i} ")
#     if i%2==0:
#      print(f" est pair")
#     else:
#      print(f" est impair")
     
#     i+=1


impairs = []
pairs = []

for i in range(1,16):
  impairs.append(i*2-1)
  pairs.append(i*2)

print(f"liste des impairs : {impairs}")
print(f"liste des pairs : {pairs}")
