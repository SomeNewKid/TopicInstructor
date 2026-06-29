"""CrewAI content crew for planning, writing, and editing a guide."""

from __future__ import annotations

from typing import Any, ClassVar, cast

from crewai import LLM, Agent, Crew, Process, Task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.project import CrewBase, agent, crew, task


@CrewBase
class ContentCrew:
    """Crew responsible for creating polished topic guide content."""

    agents: list[BaseAgent]
    tasks: list[Task]

    agents_config: ClassVar[str] = "config/agents.yaml"
    tasks_config: ClassVar[str] = "config/tasks.yaml"

    @agent
    def planner(self) -> Agent:
        """Create the planning agent."""
        return Agent(
            config=self._agent_config("planner"),
            llm=self._llm(),
        )

    @agent
    def writer(self) -> Agent:
        """Create the writing agent."""
        return Agent(
            config=self._agent_config("writer"),
            llm=self._llm(),
        )

    @agent
    def editor(self) -> Agent:
        """Create the editing agent."""
        return Agent(
            config=self._agent_config("editor"),
            llm=self._llm(),
        )

    @task
    def planning_task(self) -> Task:
        """Create the planning task."""
        return self._create_task("planning_task")

    @task
    def writing_task(self) -> Task:
        """Create the writing task."""
        return self._create_task("writing_task")

    @task
    def editing_task(self) -> Task:
        """Create the editing task."""
        return self._create_task("editing_task")

    @crew
    def crew(self) -> Crew:
        """Create the content crew."""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )

    def _llm(self) -> LLM:
        """Create the LLM instance."""
        return LLM(model="openai/gpt-4o")

    def _agent_config(self, name: str) -> dict[str, Any]:
        agents_config = cast(dict[str, dict[str, Any]], self.agents_config)
        return agents_config[name]

    def _task_config(self, name: str) -> dict[str, Any]:
        tasks_config = cast(dict[str, dict[str, Any]], self.tasks_config)
        return tasks_config[name]

    def _create_task(self, name: str) -> Task:
        task_type = cast(Any, Task)
        return cast(Task, task_type(config=self._task_config(name)))
