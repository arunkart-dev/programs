# # # # n = eval(input("Enter here : "))
# # # # if type(n) in [list,tuple,dict,set,str]:
# # # #     print("Collection Datatype !!")
# # # # print("Program ended !!")
# # # #
# # #
# # # print("Program Started ")
# # # s = input("Enter here ")
# # # if 'A' <= s <= 'Z':
# # #     print("uppercase")
# # # elif 'a'<= s <= 'z':
# # #     print('lowercase')
# # # elif '0' <= s <= '9':
# # #     print('Numeric')
# # # else:
# # #     print('special character')
# # # print('pgm ended')
# #
# # print("Normal Flow")
# # username = input("Enter username : ")
# # if username == 'xxx':
# #     user_password = int(input("Enter password "))
# #     if user_password == 143:
# #         print("Login Sucessful")
# #     else:
# #         print("Login Failed")
# #     print("Normal flow of Inner condition")
# # else:
# #     print("Invalid username")
# # print("Outer flow of condition")
#
#
# n = int(input("Enter a number : "))
# if 0 < n:
#     print("Positive number !")
#     if n%2 ==0:
#         print("Number is even !!")
#     else:
#         print("Number is odd !!")
# else:
#     print("The number is not positive !!")

n = int(input('Enter here : '))
match n:
    case 1:
        print("Sunday")
    case 2:
        print("Monday")
    case 3:
        print("Tuesday")
    case 4:
        print("Wednesday")
    case 5:
        print("Thursday")
    case 6:
        print("Friday")
    case _:
        print("Invalid day")