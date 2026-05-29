class QuizManager:
    def __init__(self):
        self.questions = []
        self.scores = []

    def add_question(self, question, options, correct_option):
        self.questions.append({"question": question, "options": options, "correct_option": correct_option})

    def display_questions(self):
        for i, question in enumerate(self.questions):
            print(f"Question {i+1}: {question['question']}")
            for j, option in enumerate(question["options"]):
                print(f"{j+1}. {option}")
            print()

    def conduct_quiz(self):
        score = 0
        for i, question in enumerate(self.questions):
            print(f"Question {i+1}: {question['question']}")
            for j, option in enumerate(question["options"]):
                print(f"{j+1}. {option}")
            answer = int(input("Enter the correct option number: "))
            if answer == question["correct_option"]:
                print("Correct answer!")
                score += 1
            else:
                print(f"Incorrect answer. The correct option was {question['correct_option']}.")
            print()
        self.scores.append(score)
        print(f"Your final score is {score} out of {len(self.questions)}")

    def view_scores(self):
        for i, score in enumerate(self.scores):
            print(f"Quiz {i+1} score: {score} out of {len(self.questions)}")

    def clear_scores(self):
        self.scores.clear()
        print("Scores cleared.")

def main():
    quiz_manager = QuizManager()
    while True:
        print("1. Add question")
        print("2. Display questions")
        print("3. Conduct quiz")
        print("4. View scores")
        print("5. Clear scores")
        print("6. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            question = input("Enter question: ")
            options = []
            for i in range(4):
                option = input(f"Enter option {i+1}: ")
                options.append(option)
            correct_option = int(input("Enter the correct option number: "))
            quiz_manager.add_question(question, options, correct_option)
        elif choice == 2:
            quiz_manager.display_questions()
        elif choice == 3:
            quiz_manager.conduct_quiz()
        elif choice == 4:
            quiz_manager.view_scores()
        elif choice == 5:
            quiz_manager.clear_scores()
        elif choice == 6:
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()