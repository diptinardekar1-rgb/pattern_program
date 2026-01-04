
def angle_triangle(n):
    for rows in range(1,n+1):
        for cols in range(1,rows+1):
            print("*",end='')
        
        print()    
        
angle_triangle(6)  


      
Weite a program right angele trangle 

def right_angle_triangle(n):
    for i in range(1,n+1):
        for j in range(i):
            print("*", end= " ")     
        print()  
        
right_angle_triangle(8)    


reverse triangle     

def reverse_triangle(n):
    for rows in range(n+1,1,-1):
        for cols in range(1,rows):
            print("@",end='')
        print()
        
reverse_triangle(6) 
reverse_triangle(9)
              
              
righte triangle number pattern  

def right_triangle(n):
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(j,end=" ")
        print()
        
right_triangle(5)                                      


same number pattern

def same_number(n):
    for i in range(1,n+1):
        for j in range(i):
            print(i,end=" ")
        print()
        
same_number(6) 


reverse number triangle 

def reverse_triangle(n):
    for i in range(n,0,-1):
        for j in range(1,i+1):
            print(j,end=" ")
        print() 
        
reverse_triangle(5)             


alphabet triangle
def alphabet_triangle(n):
    for i in range(1, n + 1):
        for j in range(i):
            print(chr(65 + j), end="")
        print()

alphabet_triangle(5)    


revers alphabet 

def reverse_alphabet_pattern(n):
    for i in range(n, 0, -1):
        for j in range(i):
            print(chr(65 + j), end=" ")
        print()

reverse_alphabet_pattern(7)


from user 

rows=int(input("enter the number of rows:"))
columns=int(input("enter the number of columns:"))

for i in range(1,rows+1):
    for j in range(1,columns+1):
        if j==3:
            print("#",end=" ")
        else:
            print("*",end=" ")
    print("\n")        
  
  
  
  
rows=int(input("enter the number of rows:"))
columns=int(input("enter the number of columns:"))

for i in range(1,rows+1):
    for j in range(1,columns+1):
        print("*" , end=" ")
    print("\n")    
        
             
             
                         
             
  