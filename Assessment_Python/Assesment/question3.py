s1 = {10, 20, 30, 40}
s2 = {30, 40, 50, 60}

##1.Add element 60 using add() and explain why duplicates are not allowed in sets. 
s1.add(60)
print(s1)

## in s2 already exist the 60. So in sets duplicate value is not allowed

##2.Add multiple elements [70, 80, 90] using update() and explain difference from add(). 
s1.update([70, 80, 90])
print(s1)

##3.Remove element 20 using remove() and explain what happens if element is not found. 
s1.remove(20)
print(s1)

##4.Remove element 100 safely using discard() and explain why it does not throw error. 
s1.discard(100)
print(s1)

## 4.Remove element 100 safely using discard() and explain why it does not throw error. 

## 5.Remove and return a random element using pop() and explain unpredictability. 
s1.pop()
print(s1)

## 6.Create a copy of set using copy() and modify the copy — verify original remains unchanged.
s1.copy()
s1.add(76)
print(s1)

 
## 7.Clear all elements using clear() and check length using len(). 
s1.clear()
print(s1)
## 8.Convert a list with duplicates [1,2,2,3,3,4] into a set and explain deduplication. 

## 9.Convert the set into a list and sort it (since sets are unordered). 