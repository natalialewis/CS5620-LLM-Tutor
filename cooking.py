from google import genai
import os
from pydantic import BaseModel, Field

# Setup local environment variable for the api key
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# Create structured output class to get both feedback and correctness
class TutorResponse(BaseModel):
    feedback: str = Field(description="Constructive feedback for the student's answer")
    is_correct: bool = Field(description="Indicates if the student's answer is correct")

# Questions
questions = [
    "What internal temperature should chicken be cooked to for safety?",
    "If a dish tastes too sour, what should you add to balance it?",
    "What is the term for cutting vegetables into thin, matchstick-sized strips?",
    "Which type of fat has a higher smoke point: Butter or Avocado Oil?",
    "If a recipe calls for heavy cream, but you don't have any, what is a good substitute?",
]

# Create loop that asks the questions until the user gets them right
for question in questions:
    correct = False
    print(f"\nCHEF TUTOR: {question}")
    
    while not correct:
        user_input = input("YOUR ANSWER: ")

        prompt = f"""
        Question: {question}
        Student's Answer: {user_input}

        If the answer is correct, give brief supporting details about why it is correct or additional context. 
        If the answer is incorrect, do not explain the correct answer. Explain why their answer is wrong and leave it at that.
        Do not give more examples of correct answers. If the only way to explain why their answer is wrong is to reveal details about the correct answer, do not provide feedback and simply state that the answer is incorrect.
        """

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "response_schema": TutorResponse
            }
        )

        result = response.parsed
        
        print(f"CHEF FEEDBACK: {result.feedback}")
        
        if result.is_correct:
            print("--- Correct! Moving to next question. ---")
            correct = True
        else:
            print("--- Not quite. Try again! ---")