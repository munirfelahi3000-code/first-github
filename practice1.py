#logical operator: - and--both are true, or- anyone True
age = 20
# is_student = True
#have_tk = 500
have_tk = 100


#print (age>=18 and 300<= have_tk)
#print (age>=18 or 300 <= have_tk)

age = 20
if age >= 18:   
 print("you are an adult")





#convert a string into a list of Characterfs
char_list = list("hello")  # output: ['h', 'e', 'l', 'l', 'o']


# convert a tuple into a list
tuple_data = (10, 20, 30)
list_data = list(tuple_data) # output: [10, 20, 30]

# Generate a sequential list of numbers using range()
range_list = list(range(1, 6))  #output: [1, 2, 3, 4, 5]



#Using List Comprehension
#Create a list of squares from 0 to 4
squares = [x**2 for x in range (5)] # output = [0, 1, 4, 9, 16]


# Create a list of ten zeros
ten_zeros = [0] * 10  #Output: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]  
