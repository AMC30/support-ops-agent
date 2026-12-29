priority = input("how urgent is it? ")
priority = priority.strip().lower()
if priority == "urgent":
    print("send to chat support within 2 minutes")
elif priority == "medium":
    print("call customer within 30 minutes")
elif priority == "normal":
    print("reply within 24 hours by email")
else:
    print("send to marian")