from ultron.infrastructure.container import container


result = container.teacher_orchestrator.teach_subject(
    subject="Physics",
    pdfs=[
        "tests/learning_data/test_physics.md"
    ],
)


print("Subject:", result["subject"])
print("Documents processed:", result["documents"])

for item in result["results"]:
    knowledge = item["knowledge"]

    print(
        "Stored:",
        len(knowledge["stored"]),
        "items"
    )

    print(
        "Metadata:",
        knowledge["metadata"]
    )


print(
    "\nKnowledge stored:"
)

print(
    container.knowledge.recall(
        "Physics"
    )
)


print(
    "\nProgress:"
)

print(
    container.progress.get(
        "Physics"
    )
)
