import re

from ultron.learning.document.structure import (
    Topic,
)


class TopicExtractor:
    """
    Extracts learning topics from chapters.
    """


    def extract(
        self,
        chapter,
    ):

        topics = []


        matches = re.findall(
            r"(?:^|\n)([A-Z][^\n]{3,60})",
            chapter.content,
        )


        for item in matches:

            topics.append(
                Topic(
                    name=item.strip()
                )
            )


        return topics
