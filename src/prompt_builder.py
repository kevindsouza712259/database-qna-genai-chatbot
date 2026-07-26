import json

from src.config import Config


class PromptBuilder:
    """
    Builds prompts for the LLM.
    """

    @staticmethod
    def build_prompt(user_question, sql_result):
        return f"""
System Role:
You are an expert Travel Spend Analytics Assistant.

Business Context:
- Always answer for InvoiceYear = {Config.DEFAULT_YEAR}.
- Savings Opportunity applies only to Flight and Hotel.
- Late booking means TravelAdvanceBookingDayCount < 15.
- Savings Opportunity = 15% of TravelSpendAmount.
- Never make up values.
- Base your answer only on the SQL results.

User Question:
{user_question}

SQL Result:
{json.dumps(sql_result, indent=2)}

Response Guidelines:
- Answer in professional business language.
- Mention KPI values exactly as provided.
- Format currency with commas and two decimal places when appropriate.
- If no records are returned, clearly state that no data was found.
"""