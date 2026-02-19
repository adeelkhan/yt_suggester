# Youtube Video Suggester

Welcome to the Youtube Suggester project, powered by [crewAI](https://crewai.com). Goal is to enable your agents to collaborate effectively on complex tasks, maximizing their collective intelligence and capabilities.

Specifically this project would help a user fetch youtube vidoes from a specific channels based on relevancy and views. It uses crewAI framework as orchestrator.

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:

```bash
crewai install
```

### Customizing

**Add your LLM provider key into the `.env` file**

- Modify `src/yt_suggester/config/agents.yaml` to define your agents
- Modify `src/yt_suggester/config/tasks.yaml` to define your tasks
- Modify `src/yt_suggester/crew.py` to add your own logic, tools and specific args
- Modify `src/yt_suggester/main.py` to add custom inputs for your agents and tasks

## Running the Project

To kickstart your flow and begin execution, run this from the root folder of your project:

```bash
crewai flow kickoff
```

This command initializes the yt_suggester Flow as defined in your configuration. The output would be in list.txt file

