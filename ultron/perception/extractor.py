class EntityExtractor:

    APPLICATIONS = [
        "vscode",
        "terminal",
        "firefox",
        "chrome",
        "calculator",
    ]

    def extract(self, text: str) -> dict[str, str]:

        entities = {}

        lower = text.lower()

        for app in self.APPLICATIONS:

            if app in lower:
                entities["application"] = app

        return entities