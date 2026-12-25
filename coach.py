print("Python skill coach")
name = input("What's your name? ")
print("Hi!", name)

topics = {
    "1": [
        ("What does print(1 + 3) show? ", "4"),
        ("What does print(4 * 2) show? ", "8"),
        ("What does print(10 / 2) show? ", "5.0"),
        ("What does print(7 % 2) show? ", "1"),
        ("What does print(2 ** 3) show? ", "8"),
    ],
    "2": [
        ("What does print(len('python')) show? ", "6"),
        ("What does print('hi' * 2) show? ", "hihi"),
        ("What does print('python'.upper()) show? ", "PYTHON"),
    ],
}
topic_names = {"1": "Math", "2": "Strings"}

print("What would you like to do?")
print("1 - Take a quiz")
print("2 - See my past results")
action = input("Your choice: ").strip()

if action == "2":
    try:
        with open("progress.txt", "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("No results yet. Take a quiz first!")
elif action == "1":
    print("Choose a topic:")
    print("1 - Math")
    print("2 - Strings")
    choice = input("Your choice: ").strip()

    if choice not in topics:
        print("Please run again and choose 1 or 2.")
    else:
        questions = topics[choice]
        score = 0
        for question, correct in questions:
            answer = input(question)
            if answer.strip().lower() == correct.lower():
                print("Correct!")
                score = score + 1
            else:
                print("Not quite. The answer is", correct)

        print(name, "your score is", score, "out of", len(questions))

        if score == len(questions):
            print("Excellent! You got everything right.")
        elif score >= len(questions) / 2:
            print("Good work. Review the questions you missed.")
        else:
            print("Keep practicing. Try again after reviewing Python basics.")

        with open("progress.txt", "a") as file:
            file.write(f"Name: {name}\n")
            file.write(f"Topic: {topic_names[choice]}\n")
            file.write(f"Score: {score}/{len(questions)}\n")
            file.write("-----\n")
        print("Your result was saved to progress.txt")
else:
    print("Please run again and choose 1 or 2.")