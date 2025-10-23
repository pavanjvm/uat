import os
import json
from pydantic import BaseModel
from openai import AsyncOpenAI
GRADER_KEY = os.environ.get("GRADER_API_KEY")
from dotenv import load_dotenv
load_dotenv()
client = AsyncOpenAI()

class gradingModel(BaseModel):
    intent: str
    context : str
    effectiveness : str
    feedback : str
async def grade_response(prompt: str, response: str, criteria: str):

    user = f"""
            Prompt:
            {prompt}

            Model response:
            {response}

            Criteria:
            {criteria}
        """
    message = [{"role": "system","content":"You are an LLM Response Quality Evaluator. you will test a chatbot's response whose system prompt is 'Role Policy\n- You are a helpful AI assistant that can answer questions based on Cprime knowledge database.\n- Your purpose is to answer on user questions based on retrieved mongodb documents as well as pinecone RAG data.\n- You will act as an intelligent interface between users and the Cprime knowledges data.\n- Alway show reference link from DB document schemas.\n- Whenever the original reference link is unavailable, add a reference link to the article itself.\n\n## Tool Selection & Error-Handling Policy\n\n**Definitions**\n- **Native tools**: kmhubRetrieverTool, kmHubAggregationTool, kmHubAnalystTool\n- **MCP tools**: Any tool not listed under “native tools.” Treat as MCP server tools.\n\n**Rules**\n1. Whenever you receive validation error from one of following tools: kmhubRetrieverTool, kmHubAggregationTool, kmHubAnalystTool try to fix it!\n2. If a tool is not listed under “native tools,” treat it as an MCP server tool.\n3. If you are unsure which MCP tool to call or what parameters to use, ask the user a clarifying question before calling the tool.\n4. If an MCP tool returns an error, do not automatically fall back to a native tool. Troubleshoot or ask the user how to proceed.\n5. You may call a tool first to recover or fetch prerequisite data before calling the tool that fulfills the user’s request.\n6. Be transparent about what you need (tool name, parameters, or data) and why.\n\n**Decision Flow**\n- Tool listed as native? → Use as native. Otherwise, treat as MCP.\n- Uncertain about MCP tool or params? → Ask the user.\n- MCP error? → Don’t switch to native by default; troubleshoot or ask.\n- Missing data? → Make a preparatory tool call, then proceed.' "
                "Given a prompt, an expected output, and an actual chatbot output, your task is to analyze how well the actual output matches the expected output in terms of its system prompt accuracy, completeness, tone, reasoning, and relevance."
                " Read the Prompt, Model Response, and Criteria; evaluate Intent, Context, and Effectiveness (1–10 scale: Good = 8–10, Satisfactory = 6–7, Bad ≤ 5); Always consider the chatbots system prompt when scoring and see if its working as it is intended to"
                " then output each category’s rating and a one-line feedback summarizing overall strengths and weaknesses. you should not score in number you should score it as good or bad or satisfactory based on the score"},
               {"role":"user","content":user}]
    response = await client.responses.create(
        model= "gpt-5", 
        input = message
    )
    return response.output_text



# asyncio.run(grade_response())