import ldap_auth


def menu():
    print("\n=== LDAP PROJECT ===")
    print("1. Login (Authenticate User)")
    print("2. List Users")
    print("3. Exit")


while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        username = input("Username: ")
        password = input("Password: ")

        if ldap_auth.authenticate_user(username, password):
            print("✅ Login Successful")
        else:
            print("❌ Login Failed")

    elif choice == "2":
        print("\nFetching users...\n")
        users = ldap_auth.list_users()

        if users:
            for user in users:
                print(user)
        else:
            print("⚠️ No users found / Not supported")

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice")