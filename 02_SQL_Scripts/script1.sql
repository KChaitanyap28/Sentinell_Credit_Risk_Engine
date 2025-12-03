SELECT * FROM lending_club_raw LIMIT 10;

SELECT 
    loan_status, 
    COUNT(*) as total_loans,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage
FROM lending_club_raw
GROUP BY loan_status;

SELECT 
    loan_status, 
    SUM(loan_amnt) as total_money_involved
FROM lending_club_raw
GROUP BY loan_status;