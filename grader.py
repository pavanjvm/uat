import os
import json
from openai import AsyncOpenAI
GRADER_KEY = os.environ.get("GRADER_API_KEY")
from dotenv import load_dotenv
load_dotenv()
client = AsyncOpenAI()

async def grade_response(prompt: str, response: str, criteria: str):

    user = f"""
            Prompt:
            {prompt}

            Model response:
            {response}

            Criteria:
            {criteria}
        """
    message = [{"role": "system","content":"You are an LLM Response Quality Evaluator. "
                "Given a prompt, an expected output, and an actual chatbot output, your task is to analyze how well the actual output matches the expected output in terms of accuracy, completeness, tone, reasoning, and relevance."
                " Read the Prompt, Model Response, and Criteria; evaluate Intent, Context, and Effectiveness (1–10 scale: Good = 8–10, Satisfactory = 6–7, Bad ≤ 5);"
                " then output each category’s rating and a one-line feedback summarizing overall strengths and weaknesses."},
               {"role":"user","content":user}]
    response = await client.responses.create(
        model= "gpt-5", 
        input = message
    )
    return response.output_text



# print(res)