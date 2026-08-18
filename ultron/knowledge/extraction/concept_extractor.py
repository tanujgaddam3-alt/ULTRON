from ultron.knowledge.models.concept import (
    Concept,
)



class ConceptExtractor:
    """
    Extracts concepts from knowledge chunks.
    """


    def __init__(
        self,
        entity_detector=None,
    ):

        self.entity_detector = (
            entity_detector
        )



    def extract(
        self,
        text: str,
    ):

        entities = []


        if self.entity_detector:

            entities = (
                self.entity_detector.detect(
                    text
                )
            )


        concepts = []


        for entity in entities:

            concepts.append(

                Concept(

                    name=entity,

                    description=text,

                    category="unknown",

                    confidence=0.5,

                )

            )


        return concepts
