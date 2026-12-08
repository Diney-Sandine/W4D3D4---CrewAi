# CrewAI – 2-Agent Technology News Newsletter

## Project Overview

This project demonstrates a sequential multi-agent workflow using CrewAI in Python. It consists of two AI agents: a Researcher and a Writer.

The Researcher searches the web for today's top 3 technology news stories using SerperDevTool. The Writer uses the research findings to create a concise technology newsletter containing exactly 5 lines.

The project demonstrates how to coordinate multiple agents, pass task outputs between agents, and use an OpenAI model to generate structured content.

## Agents

### 1. Technology News Researcher
- Searches the web using SerperDevTool.
- Identifies the top 3 technology news stories for the current day.
- Collects headlines, summaries, publication dates, and source URLs.
- Uses reliable and recent sources.
- Passes its research findings to the Writer.

### 2. Technology Newsletter Writer
- Receives the Researcher's output as task context.
- Converts the research findings into a concise newsletter.
- Uses only the information provided by the Researcher.
- Does not have access to web search tools.
- Produces a newsletter containing exactly 5 lines.

## Workflow

The project uses CrewAI's sequential process.

1. The Researcher searches the web and identifies the top 3 technology news stories.
2. The Researcher's task output is passed explicitly to the Writer through task context.
3. The Writer uses the research findings to prepare the newsletter.
4. The final newsletter is printed to the console.

## Technologies Used

- Python
- CrewAI
- CrewAI Tools
- SerperDevTool
- OpenAI LLM (GPT-4o-mini)
- Python Dotenv

## Key Concepts Demonstrated

- Multi-agent workflow using CrewAI.
- Sequential task execution.
- Assigning different responsibilities to individual agents.
- Giving tools to one agent while restricting another agent from using tools.
- Passing task outputs between agents using context.
- Using OpenAI models with CrewAI.
- Enabling CrewAI memory.
- Generating structured output with specific formatting requirements.

## Configuration

The project requires OpenAI and Serper API keys, configured through environment variables.

The Crew is configured with verbose execution enabled and memory enabled.

## Expected Output

The final output is a technology newsletter containing exactly 5 lines, covering the 3 researched news stories with a brief introduction and conclusion.

The newsletter is generated using the Researcher's findings, without additional web searches by the Writer.

## Learning Outcome

This project demonstrates how to build a simple multi-agent AI workflow where one agent gathers information and another transforms it into a useful, structured output. It highlights the importance of task context, sequential execution, tool access, and clear expected outputs when designing AI agent systems.
