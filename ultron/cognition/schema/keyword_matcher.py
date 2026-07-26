from __future__ import annotations

from ultron.cognition.schema.matcher import SchemaMatcher
from ultron.cognition.schema.models import ActivatedSchema
from ultron.cognition.schema.repository import SchemaRepository


class KeywordSchemaMatcher(SchemaMatcher):
    """
    Matches schemas using simple keyword overlap.
    """

    def __init__(
        self,
        repository: SchemaRepository,
    ):
        self.repository = repository

    def match(
        self,
        query: str,
    ) -> list[ActivatedSchema]:

        query = query.lower()

        activated: list[ActivatedSchema] = []

        for schema in self.repository.all():

            score = 0.0

            if query in schema.name.lower():
                score += 0.6

            if query in schema.description.lower():
                score += 0.4

            if score > 0:

                activated.append(
                    ActivatedSchema(
                        schema=schema,
                        activation=min(score, 1.0),
                    )
                )

        activated.sort(
            key=lambda s: s.activation,
            reverse=True,
        )

        return activated