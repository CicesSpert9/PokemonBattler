# EX1
# answer = input("What is your word?")
# sentence = input("What is your sentence?")

# if answer in sentence:
#     print("yes")
# else:
#     print("no")

#def even(number):
    #if num % 2 ==0:
        #return True
    #else:
        #return False

# numbers = []
# answer = 0

# while True:
#     answer = input("Insert a number (done to quit)")
#     if answer == "done":
#         break
#     else:
#         numbers.append(int(numbers))
# numbers.sort()
# print(numbers)
words = []


while True:
    answer = input("Enter a word(done to quit)")
    if answer == "done":
        break
    else:
        words.append(answer)

sentence = " ".join(words) 
print(sentence + ".")






