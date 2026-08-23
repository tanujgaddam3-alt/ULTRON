from ultron.core.learning_session import LearningSession

from ultron.learning.reader.manager import DocumentReaderManager
from ultron.learning.understanding.engine import UnderstandingEngine



from ultron.knowledge.graph.builder import KnowledgeGraphBuilder
from ultron.knowledge.storage.graph_store import GraphStore


reader = DocumentReaderManager()

understanding = UnderstandingEngine()



graph_builder = KnowledgeGraphBuilder()

memory = GraphStore(
    "ultron_learning.db"
)


session = LearningSession(

    reader,

    understanding,

    

    graph_builder,

    memory

)


result = session.learn(
    "tests/learning_data/test_physics.md"
)


print("\nRESULT")
print(result)
