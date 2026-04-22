t = (10, 20, 30, 40, 50, 20, 60)

#1.Count occurrences of 20 using count(). 
t.count(20)
print(t.count(20))

#2.Find index of 40 using index(). 
t.index(40)
print(t.index(40))

#3.Convert tuple to list and append 70, then convert back. 
t=list(t)
t.append(70)
t = tuple(t)
print (t)

#4.Slice tuple to get elements from index 2 to 5. 
print(t[2:6])

#5.Concatenate another tuple (80, 90). 
print(t + (80, 90))

#6.Repeat tuple 2 times using *. 
print(t * 2)

#Check if 50 exists using in..
print(50 in t)

#8.Unpack tuple into variables. 
a, b, c = (1, 2, 3)
print(a, b, c)

#9.Try modifying element and explain error (immutability concept). 
t[0] = 100