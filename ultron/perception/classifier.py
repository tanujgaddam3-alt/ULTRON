class IntentClassifier:

    def classify(self, text: str) -> tuple[str, float]:

        text = text.lower()

        if "open" in text:
            return "open_application", 0.90

        if "search" in text:
            return "search", 0.90

        if "remember" in text:
            return "memory_store", 0.95

        if "what" in text:
            return "question", 0.80

        return "conversation", 0.50