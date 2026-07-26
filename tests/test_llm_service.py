from src.llm_service import LLMService

llm = LLMService()

prompt = """
Say hello in one sentence.
"""

response = llm.generate_response(prompt)

print("=" * 60)
print(response)
print("=" * 60)