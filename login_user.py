# users = {
#     'user1':{
#         'name':"ali",
#         'password':123
#         },
#     'user2':{
#         'name':"mahdieh",
#         'password':13701370
#         },
#     'user3':{
#         'name':"kimi",
#         'password':5656
#         }
# }

# i = 1
# while i < 5:
#     first_name = input("please enter your name:\n")
#     password = input("please Enter your pass:\n")
#     userOk = False
#     for user,information in users.items():
#             if information["name"] == first_name and information["password"] == int(password):
#                     userOk = True
#     if userOk:
#         print(f"welcome {first_name} to our websites")   
#     else:
#         print("username or password is not correct")
#     i +=1           

users = {
    'kimi':132,
    'leila':321,
    'mina':5656
}
name = input("please enter your username")
password = input("please enter your password")
while name not in users or users[name] != int(password):
    print("wrong username or password")
    name = input("please enter your username")
    password = input("please enter your password")
print("welcome to website")