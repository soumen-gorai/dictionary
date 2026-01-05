info={'name':'soumen','age':20,'eligible':'true'}
print(info)

# Accessing single values
info={'name':'soumen','age':20,'eligible':'true'}
print(info['name'])
print(info.get('name'))
# two step are same but i write like this
# print(info['name2']) #here i want name2 value but i dont have name2 so raise error
#but if i write like this 
print(info.get('name2')) #here i want name2 value but i dont have name2 so print NONE
#this the two difference btween 2 step one raise error and one print none

# Accessing multiple values
info={'name':'soumen','age':20,'eligible':'true'}
print(info.values())

#accessing keys
info={'name':'soumen','age':20,'eligible':'true'}
print(info.keys())

#accessing key-value pairs
info={'name':'soumen','age':20,'eligible':'true'}
print(info.items())
for key,value in info.items():
    print("the value corresponding to the key {key} is {value} ")