"""CrewAI flow for creating topic guides."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, cast

from crewai.flow import Flow, listen, start
from pydantic import BaseModel

from topic_instructor.crews.content_crew.content_crew import ContentCrew

DEFAULT_TOPIC = "AI Agents"


class GuideCreatorState(BaseModel):
    """State shared between guide creation flow steps."""

    topic: str = ""
    final_post: str = ""


class GuideCreatorFlow(Flow[GuideCreatorState]):
    """Generate and save a polished guide for a topic."""

    @start()
    def plan_content(
        self,
        crewai_trigger_payload: dict[str, Any] | None = None,
    ) -> None:
        """Resolve the topic to pass into the content crew."""
        print("Planning content")

        if crewai_trigger_payload is None:
            self.state.topic = DEFAULT_TOPIC
            return

        topic = crewai_trigger_payload.get("topic", DEFAULT_TOPIC)
        self.state.topic = str(topic)
        print(f"Using trigger payload: {crewai_trigger_payload}")

    @listen(plan_content)
    def generate_content(self) -> None:
        """Run the content crew for the selected topic."""
        print(f"Generating content on: {self.state.topic}")
        result = cast(
            Any,
            ContentCrew().crew().kickoff(inputs={"topic": self.state.topic}),
        )

        print("Content generated")
        self.state.final_post = result.raw

    @listen(generate_content)
    def save_content(self) -> None:
        """Save the generated guide to disk."""
        print("Saving content")
        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)
        output_file = output_dir / "post.md"
        output_file.write_text(self.state.final_post, encoding="utf-8")
        print("Post saved to output/post.md")


def kickoff(topic: str = DEFAULT_TOPIC) -> None:
    """Run the guide creator flow."""
    guide_creator_flow = GuideCreatorFlow()
    guide_creator_flow.kickoff({"crewai_trigger_payload": {"topic": topic}})


def plot() -> None:
    """Generate a plot of the guide creator flow."""
    guide_creator_flow = GuideCreatorFlow()
    guide_creator_flow.plot()


def run_with_trigger() -> Any:
    """Run the flow using a JSON trigger payload argument."""
    if len(sys.argv) < 2:
        raise ValueError("No trigger payload provided. Provide JSON as an argument.")

    trigger_payload = json.loads(sys.argv[1])
    if not isinstance(trigger_payload, dict):
        raise ValueError("Trigger payload must be a JSON object.")

    guide_creator_flow = GuideCreatorFlow()
    return guide_creator_flow.kickoff({"crewai_trigger_payload": trigger_payload})
