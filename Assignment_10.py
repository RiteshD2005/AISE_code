import os
import sys
from dotenv import load_dotenv
from google import genai

load_dotenv()

# Initialize Gemini API
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("Error: Gemini API key not found!")
    print("Set GEMINI_API_KEY in PowerShell.")
    exit()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-3.8-flash"

print("AI Unit Test Generator and Bug Detector")
print("1. Generate Unit Test Cases")
print("2. Detect Bugs in Python Code")

choice = input("\nEnter your choice (1 or 2): ").strip()

if choice not in {"1", "2"}:
    print("Invalid choice!")
    sys.exit(1)

print("\nPaste your Python code below (type 'END' on a new line when finished):")
lines = []
while True:
    line = input()
    if line.strip() == "END":
        break
    lines.append(line)

code = "\n".join(lines).strip()

if not code:
    print("Error: No Python code entered.")
    sys.exit(1)

if choice == "1":
    prompt = (
        "Generate unit test cases for the following Python code. "
        "Use the unittest module and cover normal cases, edge cases, "
        "and invalid inputs.\n\n" + code
    )
elif choice == "2":
    prompt = (
        "Analyze the following Python code for bugs, logical errors, "
        "edge cases, and possible runtime errors. Explain each bug "
        "and suggest corrected code.\n\n" + code
    )

try:
    print("\nAnalyzing code... Please wait.")
    response = client.responses.create(
        model="gpt-4.1-mini",
        instructions="You are an expert Python software tester.",
        input=prompt
    )

    print("\nAI Result:\n")
    print(response.output_text)

except Exception as e:
    print("Error:", e)