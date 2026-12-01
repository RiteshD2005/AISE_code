# Develop a Python application that uses the OpenAI API/Gemini API to generate Software Requirement Specifications (SRS), user stories, or software documentation.
import os
import sys
from google import genai
from dotenv import load_dotenv

load_dotenv()

# Initialize Gemini API
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("Error: Gemini API key not found!")
    print("Set GEMINI_API_KEY in PowerShell.")
    exit()

client = genai.Client(api_key=API_KEY)

# Display menu
print("\n======================================")
print(" AI-BASED SOFTWARE DOCUMENT GENERATOR")
print("======================================")

print("1. Generate Software Requirement Specification (SRS)")
print("2. Generate User Stories")
print("3. Generate Software Documentation")

# Get user choice
choice = input("\nEnter your choice (1-3): ")

# Get project details
project = input("\nEnter your project description: ")

# Select document type
if choice == "1":
    document = "Software Requirement Specification (SRS)"
    prompt = f"""
    Generate a detailed Software Requirement Specification (SRS)
    for the following project:

    {project}

    Include these sections:
    1. Introduction
    2. Purpose
    3. Scope
    4. Functional Requirements
    5. Non-Functional Requirements
    6. Hardware and Software Requirements
    7. System Constraints
    8. Assumptions and Dependencies
    """

elif choice == "2":
    document = "User Stories"
    prompt = f"""
    Generate user stories for the following project:

    {project}

    Include:
    1. User roles
    2. User stories in the format:
       As a [user], I want [feature], so that [benefit].
    3. Acceptance criteria
    4. Priority of each user story
    """

elif choice == "3":
    document = "Software Documentation"
    prompt = f"""
    Generate complete software documentation
    for the following project:

    {project}

    Include:
    1. Project Overview
    2. Objectives
    3. System Architecture
    4. Technologies Used
    5. Installation Instructions
    6. Working of the System
    7. Modules Description
    8. Conclusion
    """

else:
    print("\nInvalid choice! Please select 1, 2, or 3.")
    exit()

# Generate document using Gemini API
try:
    print("\nGenerating document... Please wait.")

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    result = response.text

    # Display generated document
    print("\n========== GENERATED DOCUMENT ==========\n")
    print(result)

    # Save document in text file
    filename = document.replace(" ", "_").replace("(", "").replace(")", "") + ".txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(result)

    print("\n======================================")
    print("Document generated successfully!")
    print("Saved as:", filename)
    print("======================================")

except Exception as e:
    print("\nError generating document:", e)
