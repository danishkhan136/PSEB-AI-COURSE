import string

# 1. [Beginner] Personal Introduction Card

# Ask the user for their name, age, city, and favorite programming language. Display the 
# information as a neat personal introduction card, with each detail on a separate line. Use 
# meaningful variable names and clear output labels.

# name=input("enter your name");
# age_text=input("enter your age")
# age=int(age_text);
# course=input("enter your course");
# # print("my name is "+name+" and my age is "+ age +" currently I am doing "+ course);
# print("my name is",name);
# print("my age is", age);
# print("my course is", course);

# 2. [Beginner] Simple Calculator

# Ask the user to enter two numbers. Calculate and display their addition, subtraction, 
# multiplication, and division. Before dividing, check whether the second number is zero and 
# display a suitable message instead of attempting an invalid division.

# num1= int(input("enter num1 "));
# num2= int(input("enter num2 "));
# print(num1+num2);
# print(num1-num2);
# print(num1*num2);

# if num2 == 0:
#     print("wrong no")
# else:
#     print(num1 / num2);


# 3. [Beginner] Even or Odd Number Checker

# Ask the user to enter an integer. Use a conditional statement and the modulus operator (%) to determine whether the number is even or 
# odd. Display the number along with the result.

# num1= int(input("enter num1 : "));
# if num1%2 ==0:
#     print("even");
# else: 
#     print("odd");


# 4. [Beginner] Student Marks and Grade Calculator

# Ask the user to enter marks for five subjects. Calculate the total marks and percentage, assuming each subject is out of 100. Use 
# if-elif-else conditions to assign a grade: A for 80% or above, B for 70–79%, C for 60–69%, D for 50–59%, and F below 50%. Display the 
# total, percentage, and grade.

# total_marks=500;
# num1= int(input("enter num1 :"));
# num2= int(input("enter num2 :"));
# num3= int(input("enter num3 :"));
# num4= int(input("enter num4 :"));
# num5= int(input("enter num5 :"));

# obtain_marks=(num1+num2+num3+num4+num5);

# percentage=((obtain_marks/total_marks)*100);

# if percentage >=80:
#     print(percentage)
#     print("A")
# elif percentage >=70:
#     print(percentage)
#     print("B")
# elif percentage >=60:
#     print(percentage)
#     print("C")
# elif percentage >=50:
#     print(percentage)
#     print("D")
# else:
#     print(percentage)
#     print("Fail")




# 5. [Beginner] Multiplication Table Generator

# Ask the user to enter a number and generate its multiplication table from 1 to 10 using a loop. Display each calculation in a 
# readable format, such as 5 x 1 = 5.

# num= int(input("enter num "));
# for i in range(1,11):
#     print(num," x ",i," = ",num*i )

# 6. [Beginner] Guess the Secret Number

# Create a simple number-guessing game. Store a secret number in your program and repeatedly ask the user to guess it. If the guess is 
#  too high or too low, give a helpful hint. Continue until the user guesses correctly, then display how many attempts were taken.

# num  = 36
# attempts= 0;


# while(True):
#     Usernum= int(input("enter the number : "))
#     attempts += 1;

#     if Usernum == num:
#         print("correct answer the number is :",num)
#         print(attempts);
#         break;
#     elif Usernum>num:
#         print("enter smaller numver")
#     else:
#         print("enter bigger number")


# 7. [Beginner] Vowel and Consonant Counter

# Ask the user to enter a sentence. Count how many vowels and consonants it contains. Treat uppercase and lowercase letters equally, 
# and ignore spaces, numbers, and punctuation when counting letters. Display both counts.

# sentence = input("enter sentence :").lower()
# vovels=0
# consonants=0
# variable="aeiou"
# for character in sentence:
#     if(character in variable):
#         vovels +=1;
#     elif character.isalpha():
#         consonants +=1;
# print("there are ",vovels," vovels");
# print("there are ",consonants," consonants");

# 8. [Beginner] Find the Largest and Smallest Number

# Ask the user to enter five numbers and store them in a list. Without using the built-in max() and min() functions, find and display 
# the largest and smallest values. Use a loop to compare the numbers.

# number=[];
# for addnumber in range(5):
#     number.append(int(input("enter the number : ")))
# print(number)
# largest=number[0]
# smallest=number[0]
# for element in number:
#     if element > largest:
#         largest = element
#     if element < smallest:
#         smallest = element
# print(largest);
# print(smallest);

# 9. [Intermediate] Word and Character Analyzer

# Ask the user to enter a sentence or short paragraph. Analyze the text and display the total number of words, characters excluding 
# spaces, vowels, and consonants. Uppercase and lowercase letters should be counted equally, while digits and punctuation should not be 
# treated as letters.

# paragraph=input("enter the para : ").lower()
# words=paragraph.split();
# words_count=len(words);
# print("total words in para are : ",words_count);
# characters_count = 0;
# vovels=0
# consonants=0
# variable="aeiou"
# for characters in paragraph:
#     if(characters != " "):
#         characters_count += 1;
#     if(characters in variable):
#         vovels +=1;
#     elif characters.isalpha():
#         consonants +=1;
# print("total characters in papare : ",characters_count);
# print("there are ",vovels," vovels");
# print("there are ",consonants," consonants"); 

# 10. [Intermediate] Remove Duplicate Values from a List

# Given a list of numbers entered by the user, create a new list in which each value appears only once. Preserve the order in which 
# values first appeared. For example, [4, 2, 4, 7, 2, 9] should become [4, 2, 7, 9]. Do not use set() to solve this task.

# num=[]
# count=int(input("enter how many times to run loop : "))
# for i in range(count):
#     num.append(int(input("enter the number : ")))
# print(num);
# newlist=[]
# for i in num:
#     if i not in newlist:
#         newlist.append(i);
# print(newlist);

# 11. [Intermediate] Second-Largest Unique Number

# Ask the user to enter several numbers separated by spaces. Find the second-largest distinct value. For example, if the input is 10 20 
# 20 15, the answer should be 15 because the largest distinct value is 20 and the second-largest is 15. If fewer than two distinct 
# values are provided, display a helpful message.

# num=input("enter number list : ").split()
# numbers=[];
# for i in num:
#     numbers.append(int(i));
# print(numbers);
# newlist=[]
# for i in numbers:
#     if i not in newlist:
#         newlist.append(i);
# print(newlist);
# if len(newlist) >= 2:
#     print("two distinct numbers avaible")

#     largest=newlist[0];
#     for element in newlist:
#         if element>largest:
#             largest=element;
#     print(largest);#if you want to check largest number
    
#     # method 1
# #     remaining=[];
# #     for i in newlist:
# #         if i != largest:
# #             remaining.append(i);
# #     print(remaining);
# #     second_largest=remaining[0];
# #     for element in remaining:
# #         if element>second_largest:
# #             second_largest=element;
# #     print(second_largest);


#     # method 2
#     newlist.remove(largest);
#     second_largest=newlist[0];
#     for element in newlist:
#         if element>second_largest:
#             second_largest=element;
#     print(second_largest);
# else:
#     print("At least two distinct numbers are required");

# 12. [Intermediate] Word Frequency Counter

# Ask the user to enter a paragraph. Count how many times each word appears. Treat uppercase and lowercase versions of a word as the 
# same, and remove basic punctuation before counting. Store the results in a dictionary and display the words from highest frequency to 
# lowest frequency.

# paragraph=input("enter the para : ").lower()
# words=paragraph.split();
# frequency = {};
# for element in words:
#     clean_word=element.strip(string.punctuation);
#     if clean_word == "":
#         continue
#     if clean_word not in frequency:
#         frequency[clean_word]=1;
#     else:
#         frequency[clean_word] +=1;
# print(frequency);
# # print(frequency.items())
# sorted_words=sorted(frequency.items(),key=lambda item: item[1],reverse=True)
# for elements in sorted_words:
#     print(elements[0],":",elements[1]);

# 13. [Intermediate] Mini Student Gradebook

# Create a dictionary containing at least five student names and their marks. Calculate the class average, identify the student with the 
# highest marks, and display the names and marks of students who scored below the average. Make sure the output is clear and readable.

# students={
#     "ali" : 80,
#     "Danish" : 70,
#     "baki" : 40,
#     "shiza" : 45,
#     "yasir" : 85
# }
# total_marks =0;
# for elements in students.values():
#     total_marks += elements;
# average=total_marks/len(students);
# print(average);
# print("Below Average Students :")
# for element in students.items():
#     if(element[1]<average):
#         print(element[0],":",element[1]);
# # names = iter(students);
# # first_student=next(names)
# first_student = next(iter(students));
# top_student= first_student
# highest_marks=students[first_student];
# for element in students.items():
#     if(element[1]>highest_marks):
#         highest_marks= element[1]
#         top_student=element[0];
# print(f"Top student: {top_student}, Marks: {highest_marks}")

# 14. [Intermediate] Monthly Expense Tracker

# Build a simple expense tracker. Ask the user how many expense entries they want to record. For each entry, ask for a category (such as 
# food, transport, or bills) and an amount. Store the data in a dictionary, adding amounts when a category is entered more than once. At 
# the end, display total spending, average spending per category, and the category with the highest expense

# no_of_expenses= int(input("enter number of expenses :"));
# expenses={}
# for i in range(no_of_expenses):
#     Category= input("enter category :")
#     amount= float(input("enter the amount :"))
#     if Category in expenses:
#        expenses[Category]=expenses[Category]+amount;
#     else:
#         expenses[Category]= amount
# total_spending=0;
# for category in expenses.values():
#     total_spending += category
# print(f"Total spending is {total_spending}");
# if expenses:
#     average_spending = total_spending / len(expenses);
#     print(f"The average spending is {average_spending}");
#     highest_category = next(iter(expenses))
#     highest_spending = expenses[highest_category]

#     for item in expenses.items():
#         if item[1] > highest_spending:
#             highest_spending = item[1]
#             highest_category = item[0]

#     print(f"Highest spending: {highest_category} ({item[highest_spending]})")


# 15. [Intermediate] Password Strength Checker

# Ask the user to enter a password. Check whether it has at least eight characters, an uppercase letter, a lowercase letter, a number, 
# and a special character. Award one point for each condition met. Display the password strength as Weak (0–2 points), Medium
# (3–4 points), or Strong (5 points).

# password = input("Enter your password : ");
# counter= 0;
# if len(password)>=8:
#     counter +=1
# has_upper=False;
# has_lower=False;
# has_digit=False;
# has_special=False;

# for char in password:
#     if char.isupper():
#         has_upper=True
#     elif char.islower():
#         has_lower=True
#     elif char.isdigit():
#         has_digit = True
#     elif not char.isalnum() and char != " ":
#         has_special = True

# if has_upper:
#     counter +=1;
# if has_lower:
#     counter +=1;
# if has_digit:
#     counter +=1;
# if has_special:
#     counter +=1;

# if counter <= 2:
#     print("Weak")
# elif counter <=4:
#     print("Normal")
# else:
#     print("Strong")


# 16. [Intermediate] Menu-Driven Contact Book

# Create a contact book using a dictionary in which each person's name is linked to a phone number. Display a menu that lets the user 
# add a contact, search for a contact, update a phone number, delete a contact, or exit. Keep displaying the menu until 
# the user chooses to exit.

# contacts={}
# while(True):
#     print("1. Add Contact")
#     print("2. Searh Contact")
#     print("3. Update Phone Number")
#     print("4. Delete Contact")
#     print("5. Exit")

#     choice=int(input("Enter your Choice : "))

#     if choice == 1:
#         name = input("Enter Name : ").strip().lower()
#         phone = input("Enter the Contact Number : ")

#         if name in contacts:
#             print("Contact already exists")
#         else:
#             contacts[name] = phone

#     elif choice == 2:
#         Name_to_Search = input("Enter Contact Name : ").strip().lower()
#         if Name_to_Search in contacts:
#             print(f"Details : {contacts[Name_to_Search]}")
#         else:
#             print("Contact not Found in Search")

#     elif choice == 3:
#         Name_to_Update_Contact = input("Enter Contact Name To Update : ").strip().lower()
#         if Name_to_Update_Contact in contacts :
#             New_Number = input("Enter New Contact Number : ")
#             contacts[Name_to_Update_Contact] = New_Number
#         else:
#             print("Contact not Found For Update")
#     elif choice == 4:
#         Name_to_Delete_Contact=input("Enter Contact Name to Delete : ").strip().lower()
#         if Name_to_Delete_Contact in contacts :
#             del contacts[Name_to_Delete_Contact]
#         else:
#             print("Contact not Found")
#     elif choice == 5:
#         break
#     else:
#         print("Invalid Choice")


# 17. [Intermediate] Function-Based Calculator

# Create four separate functions named add(), subtract(), multiply(), and divide(). Each function should receive two numbers and return 
# the result. Ask the user for two numbers and an operation (+, -, *, or /). Call the correct function based on the selected operation. 
# Handle division by zero with an error message.

# def addition(a, b):
#     return a + b
# def subtraction(a,b):
#     return a - b
# def multiplication(a,b):
#     return a * b
# def division(a,b):
#     if(b != 0):
#         return a/b
#     else:
#         return "Cannot divide by zero"
    
# num1 = float(input("Enter numberOne : "))
# num2 = float(input("Enter numberTwo : "))
# op = input("Enter operation (+, -, *, /): ").strip()

# if op == "+":
#     print (addition(num1,num2))
# elif op == "-":
#     print(subtraction(num1,num2))
# elif op == "*":
#     print(multiplication(num1,num2))
# elif op == "/":
#     print(division(num1,num2));
# else:
#     print("InValid Operator")


# 18. [Intermediate] 3×3 Matrix

# Ask the user to enter nine integers and arrange them in a 3×3 matrix (three rows and three columns). Display the matrix, 
# calculate the sum of each row and each column, and calculate the sum of the main diagonal from the top-left corner to the 
# bottom-right corner. Use a nested list to represent the matrix.

# matrix = []

# for i in range(3):
#     row = []
#     for j in range(3):
#         val = float(input(f"Enter element [{i}][{j}]: "))
#         row.append(val)
#     matrix.append(row) 
# print("\n3x3 Matrix:")
# for row in matrix:
#     print(row)

# for i in range(3):
#     row_sum=0
#     for j in range(3):
#         row_sum += matrix[i][j]
#     print(f"Row {i} sum: {row_sum}");

# for j in range(3):
#     col_sum=0
#     for i in range(3):
#         col_sum += matrix[i][j]
#     print(f"Column {j} sum: {col_sum}");

# diagonal_sum = 0
# for i in range(3):
#     diagonal_sum += matrix[i][i]
# print(f"Diagonal sum {diagonal_sum}");

# 19. [Intermediate] Bank Account System

# Create a class named BankAccount with account_holder and balance attributes. Add deposit(), withdraw(), 
# and show_balance() methods. The deposit method should add money only when the amount is positive. The 
# withdrawal method should reject zero or negative amounts and should not allow a withdrawal greater than 
# the current balance. Create an object and demonstrate these operations.

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def show_balance(self):
        print(f"Account Holder: {self.account_holder} | Balance: {self.balance}")

    def deposit(self , amount):
        if amount > 0:
            self.balance += amount
            print (f"Deposited : {amount}")
            print (f"Total Balance : {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self,amount):
        if amount <=0 :
            print("withdraw rejected please enter positve amount to widthraw")
        elif amount > self.balance:
            print("Insufficient funds in account")
        else:
            self.balance -= amount
            print(f"Withdrew: {amount}")
            print (f"Total Balance : {self.balance}")

acc=BankAccount("Danish",2000)
acc.show_balance()
acc.deposit(7000)
acc.withdraw(2000)