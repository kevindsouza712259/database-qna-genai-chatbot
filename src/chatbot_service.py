from src.intent_router import IntentRouter
from src.sql_executor import SQLExecutor
from src.prompt_builder import PromptBuilder
from src.llm_service import LLMService


class ChatbotService:
    """
    Coordinates the complete chatbot workflow.
    """

    def __init__(self):
        self.router = IntentRouter()
        self.executor = SQLExecutor()
        self.llm = LLMService()

    def answer_question(self, question):
        """
        Process a user's question and return
        a natural language response.
        """

        # Step 1: Detect intent
        query = self.router.get_query(question)

        if query is None:
            return {
                "success": False,
                "message": (
                    "Sorry, I don't understand that question yet."
                ),
            }

        # Step 2: Execute SQL
        sql_result = self.executor.execute_query(query)

        # Step 3: Build prompt
        prompt = PromptBuilder.build_prompt(
            question,
            sql_result,
        )

        # Step 4: Generate answer
        answer = self.llm.generate_response(prompt)

        return {
            "success": True,
            "answer": answer,
        }