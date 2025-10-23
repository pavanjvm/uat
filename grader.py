import os
import json
from openai import OpenAI
GRADER_KEY = os.environ.get("GRADER_API_KEY")
from dotenv import load_dotenv
load_dotenv()
client = OpenAI()

def grade_response(prompt: str, response: str, criteria: str):

    user = f"""
            Prompt:
            {prompt}

            Model response:
            {response}

            Criteria:
            {criteria}

            Give a score like good,satisfactory or bad for each category intent, context, effectiveness
            on a scale of 1 to 10 if its from 8 to 10 then good 6 to 8 satisfctory if its less than 5 then bad
            example output:
            {{
                intent: good | bad | satisfactory,
                context: good | bad | satisfactory,
                effectiveness:  good | bad | satisfactory,
                feedback: "The response meets most criteria but could include more detail"
            }}
        """
    message = [{"role": "system","content":"You are an objective grader. Evaluate the model response against the criteria.Return only valid JSON with keys: context,intent,effectiveness, feedback (short string)."},
               {"role":"user","content":user}]
    response = client.responses.create(
        model= "gpt-5",
        temperature = 0,
        input = message
    )
    return response.output_text

res = grade_response("Explain how to profile an inbound lead based on website traffic and company size.",'''{'message': ertainly! Profiling an inbound lead effectively involves analyzing multiple data points to understand the lead's potential value, needs, and readiness to engage. Based on your interest in website traffic and company size, I will guide you through a structured approach to profile an inbound lead using these two critical factors, tying everything into a comprehensive and actionable framework.\n\n---\n\n# How to Profile an Inbound Lead Based on Website Traffic and Company Size\n\n## 1. Understanding the Importance of Lead Profiling\nProfiling helps in categorizing and qualifying inbound leads to prioritize sales engagement, tailor messaging, and allocate resources effectively. By analyzing website traffic, you gain insights into the lead's interest level and engagement, while company size provides context regarding their organizational needs, budget, and decision-making process.\n\n---\n\n## 2. Profiling Based on Website Traffic\n\n### 2.1. Analyzing Engagement Levels\n- **Visit Frequency:** Multiple visits indicate high interest or ongoing research, making these leads more promising.\n- **Page Views per Session:** A higher number of pages visited suggests deep engagement, possibly indicating a specific pain point or interest.\n- **Time Spent on Site:** Longer durations signal genuine interest and a higher likelihood of conversion.\n\n### 2.2. Identifying Intent and Content Preferences\n- **Pages Visited:** If leads visit product pages, case studies, or pricing, the intent is more explicit, helping you tailor your outreach.\n- **Download and Form Submissions:** Actions like downloading whitepapers or filling out contact forms are strong indicators of interest.\n\n### 2.3. Tracking Traffic Sources\n- **Organic Search & Referrals:** Organic traffic from search engines and trusted referrals indicate genuine interest, whereas paid traffic might need further qualification.\n- **Engagement on Specific Campaigns:** Campaign-specific traffic can signal interest in particular solutions or promotions.\n\n---\n\n## 3. Profiling Based on Company Size\n\n### 3.1. Categorizing Company Size\n- **Small Businesses (1-50 employees):** Likely to have simpler needs, smaller budgets, and quicker decision cycles.\n- **Mid-sized Companies (51-500 employees):** Often seeking scalable, flexible solutions that support growth.\n- **Large Enterprises (500+ employees):** Generally require more comprehensive, integrated solutions, longer sales cycles, and multiple stakeholder approvals.\n\n### 3.2. Inferring Purchase Potential and Needs\n- **Budget and Decision-Making Process:** Larger companies tend to have formal approval processes and larger budgets, requiring tailored enterprise solutions.\n- **Organizational Complexity:** The more extensive the organization, the more decision-makers involved, which affects engagement strategy.\n\n### 3.3. Combining Company Size with Website Engagement\n- **High engagement from a large company:** Indicates a high-potential opportunity that requires a strategic, multi-level sales approach.\n- **Low engagement from a small company:** Might suggest early-stage research; nurture this lead for future conversion.\n\n---\n\n## 4. Integrating Insights for Lead Qualification\n### 4.1. Creating Lead Segments\n- **Highly engaged, large company:** Priority for personalized outreach and dedicated account management.\n- **Moderately engaged, mid-sized company:** Nurture with targeted content and periodic check-ins.\n- **Low engagement, small company:** Entry-level nurturing, providing educational content to increase engagement.\n\n### 4.2. Developing Outreach Strategies\n- Tailor your messaging based on the company's size and engagement level, emphasizing scalability for larger firms or quick wins for smaller businesses.\n- Use personalized communication reflecting their interaction history and organizational context.\n\n---\n\n## 5. Utilizing Data and Tools for Effective Profiling\n- Leverage website analytics tools (such as Google Analytics) to track visitor behavior.\n- Use CRM integrations to record and analyze company size and engagement data.\n- Employ lead scoring models that incorporate traffic behavior and firmographics to prioritize high-value prospects.\n\n---\n\n# Conclusion\nProfiling an inbound lead based on website traffic and company size provides a strategic view of their potential, interests, and needs. By systematically analyzing engagement metrics and organizational context, you can effectively qualify leads, personalize your outreach, and optimize your conversion efforts, aligning with a data-driven approach that enhances overall sales and marketing effectiveness.\n\n---\n\nThis comprehensive approach ensures that every lead is understood in depth, enabling more targeted and efficient engagement strategies that maximize your conversion rates and long-term relationships.", 'response_time': '13.703s"''','''should  Provide a clear, sales-focused answer covering lead discovery with 
actionable steps, examples, and a recommended next action (e.g., schedule demo, prepare 
proposal, run pilot''')

# print(res)