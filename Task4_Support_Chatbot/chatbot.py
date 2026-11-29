import re

BUSINESS = "TechMart"

INTENTS = {
    "greeting": {
        "patterns": [r"\bhi\b", r"\bhello\b", r"\bhey\b"],
        "response": f"Hello! Welcome to {BUSINESS} support. How can I help you?",
    },
    "hours": {
        "patterns": [r"\bhours?\b", r"\bopen(ing)?\b", r"\bclos(e|ing)\b",
                     r"\btimings?\b"],
        "response": "We are open Monday to Saturday, 9 AM to 6 PM. "
                    "We are closed on Sundays.",
    },
    "price": {
        "patterns": [r"\bprice\b", r"\bcost\b", r"\bhow much\b"],
        "response": "Laptops start at Rs.35,000, phones at Rs.12,000 and "
                    "accessories at Rs.499.",
    },
    "shipping": {
        "patterns": [r"\bship(ping)?\b", r"\bdeliver(y)?\b"],
        "response": "Delivery takes 3 to 5 working days. Shipping is free "
                    "for orders above Rs.999.",
    },
    "returns": {
        "patterns": [r"\breturns?\b", r"\brefund\b", r"\bexchange\b"],
        "response": "You can return a product within 7 days with the bill. "
                    "Refunds are processed in 5 working days.",
    },
    "warranty": {
        "patterns": [r"\bwarranty\b", r"\bguarantee\b"],
        "response": "All products come with a 1-year manufacturer warranty.",
    },
    "contact": {
        "patterns": [r"\bcontact\b", r"\bphone\b", r"\bemail\b", r"\bcall\b"],
        "response": f"You can email us at help@{BUSINESS.lower()}.com "
                    "or call 1800-123-456.",
    },
}

EXIT_WORDS = {"bye", "exit", "quit"}


def normalize(text):
    """Lowercase, remove punctuation and extra spaces."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)
    return re.sub(r"\s+", " ", text)


def find_intent(text):
    """Return the best matching intent, or None if confidence is low."""
    best_intent, best_score = None, 0
    for name, data in INTENTS.items():
        score = sum(1 for p in data["patterns"] if re.search(p, text))
        if score > best_score:
            best_intent, best_score = name, score
    return best_intent


def is_exit(text):
    """Check if the user wants to leave."""
    return bool(set(text.split()) & EXIT_WORDS)


def show_topics():
    print("Bot: I can help with: business hours, prices, shipping, "
          "returns, warranty and contact details.")


def main():
    print(f"=== {BUSINESS} Support Assistant ===")
    print("(type 'bye', 'exit' or 'quit' to leave)\n")
    print("Bot: Hi! I am the TechMart assistant. Ask me anything.")
    failed = 0

    try:
        while True:
            raw = input("You: ")
            text = normalize(raw)

            if not text:
                print("Bot: Please type your question.")
                continue
            if is_exit(text):
                print("Bot: Thank you for contacting us. Goodbye!")
                break

            intent = find_intent(text)
            if intent:
                failed = 0
                print("Bot:", INTENTS[intent]["response"])
            else:
                failed += 1
                print("Bot: Sorry, I did not understand that.")
                if failed >= 2:
                    show_topics()
    except (KeyboardInterrupt, EOFError):
        print("\nBot: Goodbye!")


if __name__ == "__main__":
    main()
