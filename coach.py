print("Python skill coach")
name = input("What's your name?")
print("hi!",name)
questions = [
     ("what does print (1 + 3) show?","4"),
     ("What does print (4 * 2) show?","8"),
     ("What does print (10 / 2) show?","5.0"),
     ("What does print(len('python')) show? ", "6"),
     ("What does print('hi' * 2) show? ", "hihi"),
     ("What does print(7 % 2) show? ", "1"),
     ("What does print('python'.upper()) show? ", "PYTHON"),
     ("What does print(2 ** 3) show? ", "8"),
            ]
score = 0
for question ,correct in questions:
     answer = input(question)
     if answer.strip().lower() == correct:
         print("Correct!")
         score = score + 1
     else:
         print("Not quite, The number is", correct)
print(name, "Your score is",score,"out of",len(questions))
