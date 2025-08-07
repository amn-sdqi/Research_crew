from crewai import Agent, Crew,Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import (
    WebsiteSearchTool,
    PDFSearchTool,
    FileReadTool,
    DOCXSearchTool,
    TXTSearchTool,
    CSVSearchTool,
)

tool_config = dict(
    llm=dict(
        provider="google",
        config=dict(
            model="gemini-2.0-flash-lite",
        ),
    ),
    embedder=dict(
        provider="google",
        config=dict(
            model="models/embedding-001",
            task_type="retrieval_document",
        ),
    ),
)


@CrewBase
class Research_agent:
    """Research_agent crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def research_coordinator(self) -> Agent:
        return Agent(config=self.agents_config["research_coordinator"], verbose=True) # type: ignore 
    
    @task
    def synthesize_task(self) -> Task:
        return Task(
            config=self.tasks_config["synthesize_task"], # type: ignore
            agent=self.research_coordinator()
        )

    @agent
    def file_reader_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["file_reader_agent"],  # type: ignore[index]
            tools=[
                PDFSearchTool(config=tool_config),
                FileReadTool(config=tool_config),
                DOCXSearchTool(config=tool_config),
                TXTSearchTool(config=tool_config),
                CSVSearchTool(config=tool_config),
            ],
            verbose=True,
        )

    @task
    def pdf_task(self) -> Task:
        return Task(
            config=self.tasks_config["pdf_task"],  # type: ignore[index]
            agent=self.file_reader_agent(),
        )

    @agent
    def web_search_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["web_search_agent"],  # type: ignore[index]
            tools=[
                WebsiteSearchTool(website="https://www.google.com/", config=tool_config)
            ],
            verbose=True,
        )

    @task
    def web_task(self) -> Task:
        return Task(
            config=self.tasks_config["web_task"],  # type: ignore[index]
            agent=self.web_search_agent(),
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Research crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
