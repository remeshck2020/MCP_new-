import re

def detect_pii(text):
    # Mask email addresses
    text = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '[EMAIL]', text)
    # Mask URLs
    text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '[URL]', text)
    return text

# Sample questions to demonstrate the function
sample_questions = [
    "Please contact me at john.doe@example.com for more information.",
    "Visit our website at https://www.example.com for details.",
    "My email is jane.doe@example.com and my website is http://janedoe.com."
]


from cleantext import clean

def detect_pii(text):
    cleaned_text = clean(
        text,
        no_urls=True,  # Remove URLs
        no_emails=True,  # Remove emails
        replace_with_url="[URL]",  # Replace URLs with [URL]
        replace_with_email="[EMAIL]"  # Replace emails with [EMAIL]
    )
    return cleaned_text

# Sample questions to demonstrate the function
sample_questions = [
    "Please contact me at john.doe@example.com for more information.",
    "Visit our website at https://www.example.com for details.",
    "My email is jane.doe@example.com and my website is http://janedoe.com."
]

# Apply the detect_pii function to the sample questions
for question in sample_questions:
    masked_text = detect_pii(question)
    print(f"Original: {question}")
    print(f"Masked: {masked_text}\n")