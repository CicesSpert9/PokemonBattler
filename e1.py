# Exercise 2:
import random
#this function generates the average of a list
#of numbers. It takes 2 parameters: a list of
#numbers and the amount of numbers which are
#being averaged.
m
def get_average(my_list, total_nums):
    avg = 0
    while len(my_list)>0:
        avg += my_list[0]
        del my_list[0]
    avg = avg/total_nums
    return avg    

#fill a list with 10 random numbers
my_list = []
for i in range(10):
  my_list.append(random.randint(1,10))

get_average(my_list, len(my_list))
print(avg)