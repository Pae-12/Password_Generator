import random
char1 = chr(random.randint(97, 122))
char2 = chr(random.randint(97, 122))
char3 = chr(random.randint(65, 90))
char4 = chr(random.randint(65, 90))
num1 = chr(random.randint(48, 57))
num2 = chr(random.randint(48, 57))
sym1 = chr(random.randint(33, 47))
sym2 = chr(random.randint(33, 47))

lowercase = char1 + char2
uppercase = char3 + char4
digits = num1 + num2
symbols = sym1 + sym2

#Creating a password as a string
password = lowercase + uppercase + digits + symbols

#Converting the string into a list of chars
shuffle_list = []
for char in password:
    shuffle_list.append(char)

#Shuffling the chars
random.shuffle(shuffle_list)

#Converting into a string again
password = "".join(shuffle_list)

print(password)
