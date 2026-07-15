
from google import genai
from google.genai import types
import streamlit as st 
from prompts import SYSTEM_PROMPT

client = genai.Client(
          api_key=st.secrets["GEMINI_API_KEY"]
)


def ai_generate_quiz(subject, difficulty, num_questions):
          quiz_prompt = f"""
Generate a {num_questions}-question {difficulty.lower()} quiz about {subject}.

Rules:
- Use multiple-choice questions.
- Each question must have four options (A, B, C, D).
- Do not reveal the answer immediately after each question.
- At the end, provide:
    - Answer key
    - Short explanation for every answer.
- Format everything nicely using Markdown.
"""

          response = client.models.generate_content(
                    model="gemini-3.1-flash-lite",
                    contents=quiz_prompt
          )
          return response.text


def get_ai_response(messages, tutor_mode, subject, response_length):
          
          gemini_history = []
          
          for message in messages:
                    gemini_history.append(
                              types.Content(
                                        role="model" if message["role"] == "assistant" else "user",
                                        parts=[types.Part(text=message["content"])]
                              )
                    )
                    
          if tutor_mode == "Coding Mentor":
                    mode_prompt = """
Focus on programming.
Explain code step by step.
Teach best practices.
"""

          elif tutor_mode == "Homework Tutor":
                    mode_prompt = """
Guide the student.
Ask questions when appropriate.
Help them understand instead of immediately giving answers.
"""

          elif tutor_mode == "Exam Prep":
                    mode_prompt = """
Be concise.
Use bullet points.
Highlight important facts.
Mention common exam mistakes.
"""

          else:
                    mode_prompt = """
Explain concepts using very simple language,
analogies, and everyday examples.
"""
          
          if subject == "Python":
                    subject_prompt = """
The user's primary subject is Python.
Prefer Python examples whenever possible.
"""

          elif subject == "Computer Science":
                    subject_prompt = """
Focus on computer science concepts,
algorithms, networking, databases and theory.
"""

          elif subject == "Mathematics":
                    subject_prompt = """
Use mathematical notation when appropriate.
Show calculations step by step.
"""

          elif subject == "Physics":
                    subject_prompt = """
Use physics principles,
equations and real-world examples.
"""

          else:
                    subject_prompt = ""
          
          
          # Response length instructions
          if response_length == "Short":
                    length_prompt = """
Keep responses concise.
Focus only on the most important information.
Avoid unnecessary explanations unless the user asks.
"""

          elif response_length == "Medium":
                    length_prompt = """
Give balanced explanations.
Include enough detail for understanding,
but avoid making responses unnecessarily long.
"""

          else:  # Detailed
                    length_prompt = """
Give detailed step-by-step explanations.
Include examples, analogies, and deeper explanations
when they help the student understand.
"""
          
          response = client.models.generate_content(
                    model="gemini-3.1-flash-lite",
                    contents=gemini_history,
                    config=types.GenerateContentConfig(
                              system_instruction=SYSTEM_PROMPT + "\n\n" + mode_prompt + "\n\n" + subject_prompt + "\n\n" + length_prompt
                    )
          )
          
          return response.text
















