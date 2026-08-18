from dataclasses import dataclass, field
from typing import List, Dict
from uuid import uuid4



@dataclass
class TextChunk:
    """
    Represents a processed knowledge chunk.
    """


    content: str

    metadata: Dict = field(
        default_factory=dict
    )

    id: str = field(
        default_factory=lambda:
        str(uuid4())
    )



class TextProcessor:
    """
    Cleans and structures extracted documents.
    """


    def __init__(
        self,
        chunk_size: int = 500,
    ):

        self.chunk_size = chunk_size



    def clean(
        self,
        text: str,
    ):

        text = text.replace(
            "\n\n",
            "\n"
        )

        return text.strip()



    def split(
        self,
        text: str,
    ) -> List[str]:

        words = text.split()

        chunks = []

        for index in range(
            0,
            len(words),
            self.chunk_size,
        ):

            chunk = " ".join(
                words[
                    index:
                    index + self.chunk_size
                ]
            )

            chunks.append(
                chunk
            )


        return chunks



    def process(
        self,
        text: str,
    ) -> List[TextChunk]:

        cleaned = self.clean(
            text
        )


        chunks = self.split(
            cleaned
        )


        return [

            TextChunk(

                content=chunk,

                metadata={

                    "chunk_index":
                        index,

                },

            )

            for index, chunk
            in enumerate(chunks)

        ]
