# A introduction to formating and concatenation

#Example for concatenation

# greeting = 'Hello'
# name = 'Michael'
# message = greeting + ', ' + name + '. Welcome!'
# print(message)
# Output: Hello, Michael. Welcome!

#Example for formatting

greeting = 'Hello'
name = 'Michael'

message = '{}, {}. Welcome!'.format(greeting, name)
#Also possible:
# message = f'{greeting}, {name}. Welcome!'

print(message)

# To get all possible functions for a variable just: print(dir(name)) , name being the variable of choice.
# More Slicing: https://www.youtube.com/watch?v=ajrtAuDg3yw
# More formatting: https://www.youtube.com/watch?v=vTX3IwquFkc
