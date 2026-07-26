from src.sql_queries import (
    TOTAL_SPEND,
    HOTEL_SPEND,
    FLIGHT_SPEND,
    FLIGHT_SAVINGS_OPPORTUNITY,
    HOTEL_SAVINGS_OPPORTUNITY,
    TOTAL_SAVINGS_OPPORTUNITY,
    SAVINGS_PERCENTAGE,
)


class IntentRouter:
    """
    Maps user questions to SQL queries.
    """

    def __init__(self):
        self.intent_map = {
            "total spend": TOTAL_SPEND,
            "hotel spend": HOTEL_SPEND,
            "flight spend": FLIGHT_SPEND,
            "flight savings": FLIGHT_SAVINGS_OPPORTUNITY,
            "hotel savings": HOTEL_SAVINGS_OPPORTUNITY,
            "total savings": TOTAL_SAVINGS_OPPORTUNITY,
            "savings percentage": SAVINGS_PERCENTAGE,
            "savings %": SAVINGS_PERCENTAGE,
        }

    def get_query(self, user_question):
        """
        Returns the matching SQL query.

        Returns None if no match is found.
        """
        question = user_question.lower()

        for keyword, query in self.intent_map.items():
            if keyword in question:
                return query

        return None