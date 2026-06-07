print("===== Geography Quiz =====\n")

score = 0

questions = [
    ("Capital of India?", ["a) Mumbai", "b) Delhi", "c) Kolkata", "d) Chennai"], "b"),
    ("Largest ocean?", ["a) Atlantic", "b) Arctic", "c) Indian", "d) Pacific"], "d"),
    ("Which continent is Egypt in?", ["a) Asia", "b) Europe", "c) Africa", "d) Australia"], "c"),
    ("Mount Everest is located in?", ["a) Nepal", "b) India", "c) China", "d) Bhutan"], "a")
]

for question, options, correct in questions:

    print("\n" + question)

    for option in options:
        print(option)

    answer = input("Answer: ").lower()

    if answer == correct:
        score += 1
        print("Correct!")
    else:
        print("Wrong!")

print(f"\nFinal Score: {score}/4")
