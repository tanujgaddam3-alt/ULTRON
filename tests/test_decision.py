from ultron.decision.engine import DecisionEngine


def test_highest_confidence_selected():
    engine = DecisionEngine()

    result = engine.decide(
        [
            {
                "action": "Open VSCode",
                "confidence": 0.95,
            },
            {
                "action": "Open Firefox",
                "confidence": 0.60,
            },
        ]
    )

    assert result.decision is not None
    assert result.decision.action == "Open VSCode"
    assert result.decision.confidence == 0.95
    assert result.evaluated == 2