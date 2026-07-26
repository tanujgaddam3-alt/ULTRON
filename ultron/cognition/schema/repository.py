from __future__ import annotations

from ultron.cognition.schema.models import Schema


class SchemaRepository:
    """
    Stores and manages all known schemas.
    """

    def __init__(self):
        self._schemas: dict[str, Schema] = {}

    def add(
        self,
        schema: Schema,
    ) -> None:
        """
        Add or replace a schema.
        """
        self._schemas[schema.id] = schema

    def get(
        self,
        schema_id: str,
    ) -> Schema | None:
        """
        Retrieve a schema by its ID.
        """
        return self._schemas.get(schema_id)

    def remove(
        self,
        schema_id: str,
    ) -> None:
        """
        Remove a schema.
        """
        self._schemas.pop(schema_id, None)

    def all(
        self,
    ) -> list[Schema]:
        """
        Return all schemas.
        """
        return list(self._schemas.values())

    def exists(
        self,
        schema_id: str,
    ) -> bool:
        return schema_id in self._schemas

    def clear(
        self,
    ) -> None:
        self._schemas.clear()