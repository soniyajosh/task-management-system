def show_menu():
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

tasks = []

while True:
    show_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter new task: ")
        tasks.append(task)
        print("✅ Task added!")

    elif choice == "2":
        print("\n📋 Your Tasks:")
        for i, t in enumerate(tasks, start=1):
            print(f"{i}. {t}")

    elif choice == "3":
        print("👋 Bye Sonu chello!")
        break

    else:
        print("❌ Invalid choice")