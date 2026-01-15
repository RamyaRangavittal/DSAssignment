Correct_password = "openAI123"
for attempt in range(1,4):
    entered_password = input("Enter password =")
    if entered_password == Correct_password:
        print("Correct password")
        break
    else:
        print("Wrong password")
else:
    print("Account Locked")

