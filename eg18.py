day = input("Enter your day name : ").strip().lower()

if day == "saturday" or day == "sunday":
    print("Weekend")
elif day in ["monday", "tuesday", "wednesday", "thursday", "friday"]:
    print("Working day")
else:
    print("Invalid day")