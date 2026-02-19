import os
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task, before_kickoff
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import YoutubeChannelSearchTool
# from openai import embeddings
from pydantic import BaseModel

import uuid

class YTVideo(BaseModel):
    title: str = ""
    views: int = 0
    description: str = ""
    link: str = ""

class YTVideosList(BaseModel):
    channel_name: str
    videos: List[YTVideo]

@CrewBase
class YtSuggester():
    """YtSuggester crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @before_kickoff
    def prepare_inputs(self, inputs):
        # Modify inputs before the crew starts
        print("here", inputs)
        return inputs

    def __init__(self):
        # Generate a unique collection name for each run
        unique_collection_name = f"rag_youtube_{uuid.uuid4()}"

        self.youtube_channel_tool = YoutubeChannelSearchTool(
            youtube_channel_handle="https://www.youtube.com/c/mitocw",
            config=dict(
                embedding_model=dict(
                    provider="google-generativeai",
                    config=dict(
                        model="models/text-embedding-004",
                        api_key=os.environ.get("GOOGLE_API_KEY"),
                    ),
                ),
                # Add a unique collection name to force a new ChromaDB collection
                collection_name=unique_collection_name,
            ),
        )


    @agent
    def youtube_video_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['youtube_video_researcher'], # type: ignore[index]
            tools=[self.youtube_channel_tool],
            verbose=True
        )

    @agent
    def youtube_video_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['youtube_video_analyst'], # type: ignore[index]
            verbose=True
        )
    
    @task
    def yt_video_search_task(self) -> Task:
        return Task(
            config=self.tasks_config['yt_video_search_task'], # type: ignore[index]
        )

    @task
    def yt_video_analyze_task(self) -> Task:
        return Task(
            config=self.tasks_config['yt_video_analyze_task'], # type: ignore[index]
            output_pydantic=YTVideosList
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Ytvideosuggestercrew crew"""
        return Crew(
            agents=self.agents, 
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
