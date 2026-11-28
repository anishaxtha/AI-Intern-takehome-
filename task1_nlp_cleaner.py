
import json
import re
from collections import Counter


# Common English words that we don't need
STOP_WORDS = [
    "the", "is", "on", "and", "do", "i", "my", "to", "from", "or", "can", "how", "what", "after"
]


# 1. Clean the tickets
def clean_tickets(tickets):

    cleaned_tickets = []
    seen_ids = []

    for ticket in tickets:

        ticket_id = ticket["ticket_id"]
        query = ticket["query"]

        if ticket_id in seen_ids:
            continue

        seen_ids.append(ticket_id)
        if query is None or query.strip() == "":
            continue
   
        query = re.sub(r"<.*?>", "", query)
        query = " ".join(query.split())
        ticket["query"] = query

        cleaned_tickets.append(ticket)

    return cleaned_tickets


# 2. Preprocess text
def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    words = text.split()
    useful_words = []

    for word in words:
        if word not in STOP_WORDS:
            useful_words.append(word)

    return useful_words


# 3. Analyze tickets
def analyze_tickets(tickets):

    category_counts = Counter()
    keyword_counts = Counter()

    for ticket in tickets:
        category = ticket["category"]
        category_counts[category] += 1
        words = preprocess_text(ticket["query"])
        keyword_counts.update(words)
        ticket["tokens"] = words

    print("\nTicket counts by category:")

    for category, count in category_counts.items():
        print(category, ":", count)

    print("\nTop 5 keywords:")

    for word, count in keyword_counts.most_common(5):
        print(word, ":", count)


    with open("data/cleaned_tickets.json", "w", encoding="utf-8") as file:
        json.dump(tickets, file, indent=4)

    print("\nCleaned tickets saved successfully!")


# 4. Main function
def main():

    with open("data/support_tickets.json", "r", encoding="utf-8") as file:
        tickets = json.load(file)

    print("Original tickets:", len(tickets))

    cleaned_tickets = clean_tickets(tickets)

    print("Cleaned tickets:", len(cleaned_tickets))
    analyze_tickets(cleaned_tickets)



if __name__ == "__main__":
    main()
