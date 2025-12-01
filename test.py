# lst = [5,4,3,2,1]
# rse = []
# for i in lst:
#     temp = 1
#     for j in range(1,i+1):
#         temp *= j
#     rse.append(temp)
# print(rse)    

# Perform search and replace without using library functions. Given a String 
# "This is programming" find_str = "is" and replace "are" result should be "There are programming"

string = "This is programming"
find_value = "is" 
temp = ""
temp_list = []
for i in range(len(string)):
    if string[i]+string[i+1] == "is":
        print("yes")
            


