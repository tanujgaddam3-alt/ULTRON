import sqlite3

from ultron.knowledge.models import (
    KnowledgeItem,
)

from ultron.knowledge.repository.base import (
    KnowledgeRepository,
)


class SQLiteKnowledgeRepository(
    KnowledgeRepository
):
    """
    SQLite persistence for knowledge items.
    """


    def __init__(
        self,
        database="ultron_knowledge.db",
    ):

        self.connection = sqlite3.connect(
            database
        )

        self._create_table()



    def _create_table(
        self,
    ):

        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS knowledge(
                id TEXT PRIMARY KEY,
                data TEXT NOT NULL
            )
            """
        )

        self.connection.commit()



    def save(
        self,
        item: KnowledgeItem,
    ) -> KnowledgeItem:

        identifier = (
            item.id
        )


        self.connection.execute(
            """
            INSERT OR REPLACE INTO knowledge
            VALUES (?,?)
            """,
            (
                identifier,
                item.model_dump_json(),
            ),
        )


        self.connection.commit()


        return item



    def get(
        self,
        identifier: str,
    ) -> KnowledgeItem | None:

        row = self.connection.execute(
            """
            SELECT data
            FROM knowledge
            WHERE id=?
            """,
            (identifier,),
        ).fetchone()


        if row is None:
            return None


        return KnowledgeItem.model_validate_json(
            row[0]
        )



    def search(
        self,
        query: str,
    ) -> list[KnowledgeItem]:

        rows = self.connection.execute(
            """
            SELECT data
            FROM knowledge
            """
        ).fetchall()


        query = query.lower()


        results = []


        for row in rows:

            item = (
                KnowledgeItem
                .model_validate_json(
                    row[0]
                )
            )


            if query in (
                item.content.lower()
            ):

                results.append(
                    item
                )


        return results



    def list_all(
        self,
    ) -> list[KnowledgeItem]:

        rows = self.connection.execute(
            """
            SELECT data
            FROM knowledge
            """
        ).fetchall()


        return [
            KnowledgeItem.model_validate_json(
                row[0]
            )
            for row in rows
        ]



    def delete(
        self,
        identifier: str,
    ) -> bool:

        cursor = self.connection.execute(
            """
            DELETE FROM knowledge
            WHERE id=?
            """,
            (identifier,),
        )


        self.connection.commit()


        return cursor.rowcount > 0
