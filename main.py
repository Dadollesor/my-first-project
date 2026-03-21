#simple patters
for i in range (1, 6):
  print ((str(i) + " ")* i)
  
print("\n")
    
#s# Print sequential numbers in each row
for i in range(1, 6):        
    for j in range(1, i + 1): 
        print(j, end=" ")     
    print()  
    
print("\n")                 

#continuos sequential number 
count =1
for i in range (1, 6):
    for j in range (i):
        print(count, end=" ")
        count +=1
    print()
    
print("\n")
