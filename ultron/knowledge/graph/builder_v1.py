import re


class KnowledgeGraphBuilder:
    """
    Builds a knowledge graph from KnowledgeUnits.

    Converts extracted knowledge into:

    Entity
        |
      relation
        |
    Entity
    """

    def build(
        self,
        knowledge_units,
    ):

        graph = {

            "nodes": set(),

            "edges": []

        }


        seen_edges = set()


        for unit in knowledge_units:


            knowledge_text = self.collect_text(
                unit
            )


            sentences = self.split_sentences(
                knowledge_text
            )


            for sentence in sentences:


                relations = self.extract_relations(
                    sentence
                )


                for source, relation, target in relations:


                    graph["nodes"].add(
                        source
                    )

                    graph["nodes"].add(
                        target
                    )


                    edge_key = (
                        source,
                        relation,
                        target
                    )


                    if edge_key not in seen_edges:

                        graph["edges"].append(

                            {
                                "source": source,

                                "relation": relation,

                                "target": target

                            }

                        )

                        seen_edges.add(
                            edge_key
                        )


        graph["nodes"] = list(
            graph["nodes"]
        )


        return graph



    def collect_text(
        self,
        unit
    ):

        text = []


        text.extend(
            unit.relationships
        )

        text.extend(
            unit.definitions
        )

        text.extend(
            unit.rules
        )

        text.extend(
            unit.examples
        )


        return " ".join(
            text
        )



    def split_sentences(
        self,
        text
    ):

        return [
            s.strip()
            for s in re.split(
                r"[.!?\n]",
                text
            )
            if len(s.strip()) > 5
        ]



    def extract_relations(
    self,
    sentence
):

     text = sentence.lower()

     relations = []


    # Physics

     if "force" in text and "acceleration" in text:
        relations.append(
            (
                "Force",
                "causes",
                "Acceleration"
            )
        )


     if "acceleration" in text and "velocity" in text:
        relations.append(
            (
                "Acceleration",
                "changes",
                "Velocity"
            )
        )


     if "mass" in text and "acceleration" in text:
        relations.append(
            (
                "Mass",
                "affects",
                "Acceleration"
            )
        )


     if "velocity" in text and "displacement" in text:
        relations.append(
            (
                "Velocity",
                "depends on",
                "Displacement"
            )
        )


     if "velocity" in text and "time" in text:
        relations.append(
            (
                "Velocity",
                "depends on",
                "Time"
            )
        )


    # Mathematics

     if "derivative" in text and "change" in text:
        relations.append(
            (
                "Derivative",
                "measures",
                "Rate Of Change"
            )
        )


     if "derivative" in text and "velocity" in text:
        relations.append(
            (
                "Derivative",
                "describes",
                "Velocity"
            )
        )


     if "integral" in text and "accumulate" in text:
        relations.append(
            (
                "Integral",
                "accumulates",
                "Quantity"
            )
        )


     if "function" in text and "input" in text:
        relations.append(
            (
                "Function",
                "maps",
                "Input"
            )
        )


     if "equation" in text and "solve" in text:
        relations.append(
            (
                "Equation",
                "solves",
                "Problem"
            )
        )


     if "matrix" in text and "transformation" in text:
        relations.append(
            (
                "Matrix",
                "represents",
                "Transformation"
            )
        )


     if "probability" in text and "uncertainty" in text:
        relations.append(
            (
                "Probability",
                "measures",
                "Uncertainty"
            )
        )


     return relations