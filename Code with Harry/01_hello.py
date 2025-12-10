print("Hello world")
# a= int(input("Enter a number: "))

# print(a**a)
print(" \n\n\n\n\n-------------DATA TYPES IN PYTHON-------------\n")
b = "31"
b = int(b)
print(b)
b = str(b)
print(b)
b = float(b)
print(b)
b = complex(b)
print(b)
b = bool(b)
print(b)

# STRING IN PYTHON IS IMMUTABLE ( YOU CANNOT CHANGE IT AFTER DECLARATION )
print("\n\n\n\n\n-------------STRINGS IN PYTHON-------------\n ")
name = "Rohit"
print("name: ",len(name))

#SLICING STRING IN PYTHON
slicedString = name[0:3]
# 0,1,2 include honge, 3 include nhi hoga
print("Sliced name: ",slicedString)
print(name[:4]) # same as name[0:4] Rohi
print(name[1:]) # same as name[1:len(name)] ohit
print(name[-4:-1]) # ohi

# SLICING WITH SKIP VALUE 
print(name[0:5:2]) # Rht
print(name[::2]) # Rht

# REVERSE A STRING USING SLICING
print(name[::-1]) # tihoR

# STRING METHODS IN PYTHON
myString = "   Hello World! Welcome to Python programming. Hello everyone!   "
print(myString.lower())
print(myString.upper())
print(myString.strip()) # removes leading and trailing spaces
print(myString.replace("Hello", "Hi"))
print(myString.split(" ")) # splits the string at spaces and returns a list of words
print(myString.count("Hello")) # counts occurrences of substring
print(myString.find("Python")) # returns the starting index of substring
print(myString.index("World")) # returns the starting index of substring
print(myString.startswith("   Hello")) # checks if string starts with substring
print(myString.endswith("everyone!   ")) # checks if string ends with substring 

print("\n\n\n\n\n-------------LISTS IN PYTHON-------------\n ")
# LISTS ARE MUTABLE UNLIKE STRINGS
# MOREOVER LISTS CAN STORE MULTIPLE DATA TYPES SIMULATANEOUSLY
myList = [1, 2.5, "Hello", True]
print(myList)
print(myList[1:3])
myList[0] = 2 # LISTS ARE MUTABLE
print(myList)

# LIST METHODS IN PYTHON
myList.append("New Item")
print(myList)
myList.insert(1, "Inserted Item")
print(myList)
myList.remove(2.5)
print(myList)
poppedItem = myList.pop(1)
print("Popped Item: ", poppedItem)
print(myList)
# myList.sort() # This will give error because list has multiple data types
l1 = [3,1,4,2]
l1.sort() # This will give error because list has multiple data types
print(l1)   


print("\n\n\n\n\n-------------TUPLES IN PYTHON-------------\n ")
# TUPLES IN PYTHON ARE IMMUTABLE AND CAN STORE MULTIPLE DATA TYPES SIMULATANEOUSLY
tupleWith1Element = (1,) # comma is necessary for single element tuple
print(tupleWith1Element)
myTuple = (1, 2.5, "Hello", True)
print(myTuple)  
print(myTuple[1:3])
# myTuple[0] = 2 # This will give error because tuples are immutable    
#METHODS IN TUPLES
print(myTuple.count("Hello")) # counts occurrences of elements in tuple
print(myTuple.index(2.5)) # returns the starting index of element in tuple 
print(1 in myTuple) # checks if item is present in tuple and returns boolean value
print(4 in myTuple) # False
print(myTuple * 2) # repeats the tuple twice
# print(max(myTuple)) # This will give error because tuple has multiple data types
print(len(myTuple))

print("\n\n\n\n\n-------------DICTIONARIES IN PYTHON-------------\n ")
# DICTIONARIES IN PYTHON ARE KEY-VALUE PAIRS AND ARE MUTABLE, UNORDERED, INDEXED,AND CANNOT CONTAIN DUPLICATE KEYS
myDict = {"Name": "Rohit",
          "Age": 25,
          "IsStudent": False,
          "Courses": ["Math", "Science", "Art"]}
print(myDict)
print(myDict["Name"])
myDict["Age"] = 26 # MODIFYING VALUE
print(myDict)
print(myDict.items())
print(myDict.keys())
print(myDict.values())
myDict["Grade"] = "A" # ADDING NEW KEY-VALUE PAIR
print(myDict)
myDict.pop("IsStudent") # REMOVING KEY-VALUE PAIR
print(myDict)

# print(myDict["Class"]) # returns an error
print(myDict.get("Class")) # returns None instead of error
myDict.clear()
print(myDict)


print("\n\n\n\n\n-------------SETS IN PYTHON-------------\n ")
# SETS IN PYTHON ARE UNORDERED, UNINDEXED, AND DO NOT ALLOW DUPLICATE VALUES
# creating an empty set
emptySet = set()
print(emptySet)
mySet = {1, 2, 3, 4, 4, 5}
print(mySet) # duplicate 4 will be removed
mySet.add(6)
print(mySet)
mySet.remove(3)
print(mySet)
# mySet.remove(10) # This will give error because 10 is not present in set
mySet.discard(10) # This will not give error even if 10 is not present in set
print(mySet)
print(len(mySet))
# len clear pop remove discard issubset issuperset are the methods of set
s1 = {1,2,3}
s2 = {3,4,5}
print(s1.union(s2))
print(s2.intersection(s1))
print(s2.difference(s1))
print(s2.symmetric_difference(s1))
print({1}.issubset(s1))