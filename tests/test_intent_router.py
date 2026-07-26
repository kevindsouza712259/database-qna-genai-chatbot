from src.intent_router import IntentRouter

router = IntentRouter()

questions = [
    "What is total spend?",
    "Show hotel spend",
    "How much did we spend on flights?",
    "What is the flight savings opportunity?",
    "Show total savings opportunity",
    "What is the savings percentage?",
]

for question in questions:
    print("=" * 60)
    print("Question:", question)

    query = router.get_query(question)

    if query:
        print("Matched Successfully")
    else:
        print("No Match Found")