TOTAL_SPEND = """
SELECT
    ROUND(SUM(TravelSpendAmount), 2) AS TotalSpend
FROM travel_data
WHERE InvoiceYear = 2025;
"""

HOTEL_SPEND = """
SELECT
    ROUND(SUM(TravelSpendAmount), 2) AS HotelSpend
FROM travel_data
WHERE InvoiceYear = 2025
  AND SpendEventFlag = 'Hotel';
"""

FLIGHT_SPEND = """
SELECT
    ROUND(SUM(TravelSpendAmount), 2) AS FlightSpend
FROM travel_data
WHERE InvoiceYear = 2025
  AND SpendEventFlag = 'Flight';
"""

FLIGHT_SAVINGS_OPPORTUNITY = """
SELECT
    ROUND(SUM(TravelSpendAmount) * 0.15, 2) AS FlightSavingsOpportunity
FROM travel_data
WHERE InvoiceYear = 2025
  AND SpendEventFlag = 'Flight'
  AND TravelAdvanceBookingDayCount < 15;
"""

HOTEL_SAVINGS_OPPORTUNITY = """
SELECT
    ROUND(SUM(TravelSpendAmount) * 0.15, 2) AS HotelSavingsOpportunity
FROM travel_data
WHERE InvoiceYear = 2025
  AND SpendEventFlag = 'Hotel'
  AND TravelAdvanceBookingDayCount < 15;
"""

TOTAL_SAVINGS_OPPORTUNITY = """
SELECT
    ROUND(
        SUM(
            CASE
                WHEN SpendEventFlag IN ('Flight', 'Hotel')
                     AND TravelAdvanceBookingDayCount < 15
                THEN TravelSpendAmount * 0.15
                ELSE 0
            END
        ),
    2) AS TotalSavingsOpportunity
FROM travel_data
WHERE InvoiceYear = 2025;
"""

# Note:
# The assignment specifies Savings % = Total Spend / Total Savings,
# but this implementation uses the standard business definition:
# (Total Savings / Total Spend) * 100.
SAVINGS_PERCENTAGE = """
SELECT
    ROUND(
        (
            (
                SELECT SUM(TravelSpendAmount) * 0.15
                FROM travel_data
                WHERE InvoiceYear = 2025
                  AND SpendEventFlag IN ('Flight', 'Hotel')
                  AND TravelAdvanceBookingDayCount < 15
            )
            /
            (
                SELECT SUM(TravelSpendAmount)
                FROM travel_data
                WHERE InvoiceYear = 2025
            )
        ) * 100,
        2
    ) AS SavingsPercentage;
"""