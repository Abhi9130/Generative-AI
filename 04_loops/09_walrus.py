#value = 13 
# reminder = value % 5 
# if reminder:
    # print(f"Not disible , reminder is {reminder}")

# value = 13 
# if(reminder := value % 5):
    # print(f"Not disible, reminder is {reminder}")

# available_size = [ "small", "medium" , "large"]
# if (requested_size := input ("Enter your chai cup size: ")) in available_size:
#     print(f"Serving {requested_size } chai")
# else:
#     print(f"Size is unavailable - {requested_size}")

flavors = ["masala" , "lemon", "mint"]
print("Available flavors: ", flavors)

while (flavor := input ("Choose your falvor:")) not in flavors:
    print(f"Sorry,{flavor} is not available")

print(f"You choose {flavor} chai")
