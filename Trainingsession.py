while True:
        topic = input("Enter what topic you have studied (Maths/Physics/ComputerScience): ").strip()
        if topic in ("Maths", "Physics", "ComputerScience"):
            break
        print("Please choose from given subjects.")

    try:
        minutes = float(input("Enter the number of minutes you have studied: ").strip())
        print(f"Topic logged: {topic} ({minutes} mins)")
        if minutes >= 25:
            print("Solid focus block complete.")
        else:
            print("Warm-up block logged.")
    except ValueError:
        print("Enter a proper value.")
