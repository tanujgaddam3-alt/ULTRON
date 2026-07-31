from ultron.infrastructure.container import container


def main():
    print("=" * 60)
    print("ULTRON ONLINE")
    print("Type 'exit' to quit.")
    print("=" * 60)

    while True:
        user_input = input("\nYou > ").strip()

        if user_input.lower() in ("exit", "quit"):
            print("ULTRON shutting down...")
            break

        try:
            # Stage 1: Perception
            perception = container.perception.perceive(user_input)

            # Stage 2: Understanding
            understanding = container.understanding.understand(perception)

            # Stage 3: Context
            context = container.context.build(understanding)

            # Stage 4: Cognition
            result = container.cognitive_service.think(context)

            print("\nULTRON >")
            print(result)

        except Exception as e:
            import traceback
            traceback.print_exc()


if __name__ == "__main__":
    main()