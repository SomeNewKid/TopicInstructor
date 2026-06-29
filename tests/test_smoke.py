"""Smoke tests for the project test suite."""


def test_test_suite_is_configured() -> None:
    """Verify pytest can collect and run project tests."""
    assert True


def test_flow_imports() -> None:
    """Verify the CrewAI flow module can be imported."""
    from topic_instructor.flow import GuideCreatorFlow

    assert GuideCreatorFlow.__name__ == "GuideCreatorFlow"
