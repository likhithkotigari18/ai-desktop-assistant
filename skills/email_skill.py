import datetime

mock_emails = [
    {
        "sender": "boss@company.com",
        "subject": "Important Project Update",
        "preview": "Please make sure to submit the report by EOD.",
        "time": "10:30 AM"
    },
    {
        "sender": "newsletter@techdaily.com",
        "subject": "Your Daily Tech News",
        "preview": "Here are the top stories in tech today: AI breakthroughs...",
        "time": "08:15 AM"
    },
    {
        "sender": "noreply@bank.com",
        "subject": "Your monthly statement is ready",
        "preview": "Your statement for the previous month is now available online.",
        "time": "Yesterday"
    }
]

def check_unread_emails():
    count = len(mock_emails)
    if count == 0:
        return "You have no unread emails."
    
    response = f"You have {count} unread emails. "
    response += f"The latest one is from {mock_emails[0]['sender']} about '{mock_emails[0]['subject']}'."
    return response

def get_emails():
    return mock_emails
