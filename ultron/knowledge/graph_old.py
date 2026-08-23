from ultron.knowledge.entity import Entity
from ultron.knowledge.relationship import Relationship


class KnowledgeGraph:
    """
    Core graph structure for ULTRON knowledge.

    Responsible for:
    - storing entities
    - storing relationships
    - traversing connections
    """


    def __init__(self):

        self.entities: dict[str, Entity] = {}

        self.relationships: list[
            Relationship
        ] = []



    def add_entity(
        self,
        entity: Entity,
    ) -> Entity:
        """
        Add or update an entity.
        """

        self.entities[
            entity.name
        ] = entity

        return entity



    def get_entity(
        self,
        name: str,
    ) -> Entity | None:

        return self.entities.get(
            name
        )



    def add_relationship(
        self,
        relationship: Relationship,
    ) -> Relationship:
        """
        Connect two entities.
        """

        self.relationships.append(
            relationship
        )

        return relationship



    def find_relationships(
        self,
        entity_name: str,
    ) -> list[Relationship]:
        """
        Find all connections involving entity.
        """

        results = []


        for relation in self.relationships:

            if (
                relation.source_id
                == entity_name

                or

                relation.target_id
                == entity_name
            ):

                results.append(
                    relation
                )


        return results



    def neighbors(
        self,
        entity_name: str,
    ) -> list[Entity]:
        """
        Return connected entities.
        """

        connected = []


        for relation in self.find_relationships(
            entity_name
        ):

            if relation.source_id == entity_name:

                entity = self.get_entity(
                    relation.target_id
                )

            else:

                entity = self.get_entity(
                    relation.source_id
                )


            if entity:
                connected.append(
                    entity
                )


        return connected
