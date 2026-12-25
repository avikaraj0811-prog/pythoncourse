def shutdown(user_input):
    choice = user_input.strip().lower()
    if choice == "yes":
        print("Shutting down")
    elif choice == "no":
        print("Abort shutdown")
    else:
        print("Sorry wrong input, try again")
maybe = input("Are you sure you want to shutdown? ")
shutdown(maybe)