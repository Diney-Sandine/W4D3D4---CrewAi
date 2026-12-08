# CrewAI – AI Travel Planner Agent

## Project Overview

A beginner-level AI Travel Planner built using the CrewAI framework and OpenAI's GPT-4o-mini model.

The application accepts a city name from the user and generates recommendations for three must-visit places in that city.

For each recommended destination, the agent provides:
- Place name
- Brief description
- Reason to visit
- Best time to visit

The project demonstrates the fundamental concepts of building and executing AI agents using CrewAI.

## Technologies Used

- **Programming Language:** Python
- **AI Framework:** CrewAI
- **LLM Provider:** OpenAI
- **LLM Model:** GPT-4o-mini
- **Environment Management:** python-dotenv

## Project Structure

- `main.py` – Main application containing the agent, task and crew definitions.
- `.env` – Stores the OpenAI API key.
- `requirements.txt` – Contains project dependencies.

## Agent Configuration

**Agent Name:** Travel Planner

| Attribute | Configuration |
|---|---|
| Role | Travel Planner |
| Goal | Suggest 3 must-visit places in the given city |
| Backstory | Experienced travel planner with 10+ years of experience and 1,000+ travel plans |
| LLM | OpenAI GPT-4o-mini |
| Verbose | True |

## Task Configuration

**Task Name:** Travel Guide Preparation

| Attribute | Description |
|---|---|
| Description | Prepare a travel guide for the city provided by the user |
| Expected Output | Exactly 3 must-visit places with descriptions, reasons to visit and best visiting times |
| Assigned Agent | Travel Planner |

## Crew Configuration

The Crew manages the execution of the Travel Planner Agent and its assigned task.

| Attribute | Configuration |
|---|---|
| Agents | Travel Planner |
| Tasks | Travel Guide Preparation |
| Process | Sequential |
| Verbose | True |

## Application Workflow

1. Load environment variables from the `.env` file.
2. Initialize the OpenAI GPT-4o-mini language model.
3. Accept the destination city from the user.
4. Initialize the Travel Planner Agent.
5. Assign the travel guide preparation task.
6. Create the Crew with a sequential execution process.
7. Execute the Crew using the provided city as input.
8. Display the generated travel recommendations.

## Core CrewAI Concepts

| Component | Purpose |
|---|---|
| LLM | Provides the intelligence behind the agent |
| Agent | Defines the role, goal and backstory |
| Task | Defines the work to be performed and expected output |
| Crew | Organizes agents and tasks |
| Sequential Process | Executes tasks one after another |
| Kickoff | Initiates Crew execution |
| Verbose | Displays detailed execution information |

## Expected Output

The application generates a travel guide containing exactly three recommended tourist attractions for the city entered by the user.

Each recommendation includes its name, description, reason to visit and best time to visit.

## Learning Outcomes

- Understanding the fundamentals of CrewAI.
- Initializing OpenAI as the LLM provider.
- Managing API credentials using environment variables.
- Creating AI agents with defined roles, goals and backstories.
- Defining tasks and expected outputs.
- Assigning tasks to agents.
- Creating and executing a Crew.
- Passing dynamic user inputs to CrewAI.
- Understanding sequential task execution.

## Future Enhancements

- Integrate web search tools for live travel information.
- Introduce multiple agents for hotel and restaurant recommendations.
- Add a travel budget planner.
- Generate day-wise travel itineraries.
- Implement hierarchical agent collaboration.
- Generate structured JSON travel recommendations.

---

**Project:** AI Travel Planner using CrewAI  
**Difficulty Level:** Beginner  
**Framework:** CrewAI  
**LLM:** OpenAI GPT-4o-mini# W4D3 - CrewAi

