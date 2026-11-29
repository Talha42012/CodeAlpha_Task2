from preprocess import preprocess_text

questions = [
    "How can I pay my university fees?",
    "WHERE can I check my results?",
    "What are the admission requirements?"
]

for question in questions:

    cleaned_text = preprocess_text(question)

    print("Original:", question)
    print("Processed:", cleaned_text)
    print("-" * 50)