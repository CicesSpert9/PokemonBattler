import random
from time import sleep

months = ['january', 'febuary', 'march', 'april', 'may','june','july','august','september','october','novemeber','december']
fortunes = ['You will get good grades','You will win the lottery','You will get a F on your test','You will have a great year','You will have a bad year', 'You will lose something very important to you this year.']


# Generating fortune -> taking in 1 month, months (list) is a global variable
def generate_fortune(month):
  fortune_idx = (months.index(month) * random.randint(1,3)) % len(fortunes) 
  print(fortunes[fortune_idx])
  
# Gathering information from user (month)
def gather_information():
  while True:
    birth_month = input("What month were you born in?\n")
    if birth_month.lower() in months:
      print("Calculating fortune...")
      sleep(2)
      generate_fortune(birth_month.lower())
      return
    else:
      print("Please enter a real month.")

# main methodsadggjhsagdjhksadjhk
def main():
  answer = input('Would you like your fortune told?\n')
  while answer.lower() != 'no':
    if answer.lower() == 'yes': 
      gather_information()
      answer = input("\nWould you like another fortune?\n")
    else:
      print('Im sorry I did not understand that {}. Please try again.'.format(answer))
      print('Ok, goodbye then.')

if __name__ == '__main__':
  main()
