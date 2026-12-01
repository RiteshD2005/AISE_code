# Develop a Python application that generates source code and performs code review using an AI API (ChatGPT/Gemini).
import os
from google import genai

# Gemini API
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-3.8-flash"

# Generate AI Response
def ask_ai(prompt):
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )
        return response.text
    except Exception as e:
        print("API Error:", e)
        return None


# Generate Source Code
def generate_code():
    description = input("Enter program description: ")

    prompt = f"Generate complete Python code for: {description}"

    result = ask_ai(prompt)

    if result:
        print("\nGenerated Code:\n", result)

        # Remove code fences
        result = result.replace("```python", "").replace("```", "")

        with open("generated_code.py", "w") as file:
            file.write(result)

        print("\nCode saved in generated_code.py")


# Code Review
def review_code():
    filename = input("Enter Python file name: ")

    try:
        with open(filename, "r") as file:
            code = file.read()

        prompt = f"Review this code, find bugs, errors and suggest improvements:\n{code}"

        result = ask_ai(prompt)

        if result:
            print("\nCode Review:\n", result)

            with open("code_review_report.txt", "w") as file:
                file.write(result)

            print("\nReport saved in code_review_report.txt")

    except FileNotFoundError:
        print("File not found!")


# Main Menu
while True:
    print("\n===== AI Source Code Generator & Reviewer =====")
    print("1. Generate Source Code")
    print("2. Perform Code Review")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        generate_code()
    elif choice == "2":
        review_code()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
