friends = ["Riba", "Rida", "Apple", False, 3.09, 345]
print(friends[0])  #TypeError: 'str' object does not support item assignment
friends[0] = 'grapes' #unlike strings lists are immutable
print(friends[0])
print(friends[1:4])
