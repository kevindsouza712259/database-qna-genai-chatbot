from src.prompt_builder import PromptBuilder

sample_result = [
    {
        "TotalSpend": 7726595.01
    }
]

prompt = PromptBuilder.build_prompt(
    "What is the total spend?",
    sample_result
)

print(prompt)