import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from preprocess import preprocess_text

# Load FAQ dataset
df = pd.read_csv("faq.csv")

# Preprocess FAQ questions
df["cleaned_question"] = df["question"].apply(preprocess_text)

# Create TF-IDF vectors
vectorizer = TfidfVectorizer()

faq_vectors = vectorizer.fit_transform(df["cleaned_question"])


def get_answer(user_question):

    cleaned_user_question = preprocess_text(user_question)

    user_vector = vectorizer.transform([cleaned_user_question])

    similarities = cosine_similarity(user_vector, faq_vectors)

    best_match_index = similarities.argmax()

    best_score = similarities[0][best_match_index]

    if best_score < 0.15:
        return "Sorry, I couldn't find a relevant answer to your question."

    return df.iloc[best_match_index]["answer"]


if __name__ == "__main__":

    print("University FAQ Chatbot")
    print("Type 'exit' to stop.")

    while True:

        user_question = input("\nYou: ")

        if user_question.lower() == "exit":
            print("Chatbot: Goodbye!")
            break

        answer = get_answer(user_question)

        print("Chatbot:", answer)