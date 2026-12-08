
import os
from datetime import datetime

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool

# Load environment variables
load_dotenv()

# Initialize OpenAI LLM
llm = LLM(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY")
)

# Initialize Serper search tool
search_tool = SerperDevTool()

# Get today's date
today = datetime.now().strftime("%B %d, %Y")

# --------------------------------------------------
# AGENT 1: RESEARCHER
# --------------------------------------------------

researcher = Agent(
    role="Technology News Researcher",
    goal=(
        f"Find today's top 3 technology news stories "
        f"for {today}, using reliable and recent sources."
    ),
    backstory=(
        "You are an experienced technology news researcher. "
        "You specialize in identifying important technology "
        "developments from credible sources. You verify "
        "publication dates and focus only on news relevant "
        "to today's date."
    ),
    llm=llm,
    tools=[search_tool],
    verbose=True,
    allow_delegation=False
)

# --------------------------------------------------
# AGENT 2: WRITER
# --------------------------------------------------

writer = Agent(
    role="Technology Newsletter Writer",
    goal=(
        "Convert the research findings into a concise, "
        "engaging technology newsletter."
    ),
    backstory=(
        "You are a professional newsletter writer who "
        "specializes in technology news. You write clear, "
        "simple, engaging content for busy readers. "
        "You use only the research provided to you and "
        "never search the web or invent facts."
    ),
    llm=llm,
    tools=[],
    verbose=True,
    allow_delegation=False
)

# --------------------------------------------------
# TASK 1: RESEARCH
# --------------------------------------------------

research_task = Task(
    description=(
        f"Research today's top 3 technology news stories "
        f"for {today}.\n\n"
        "Use the SerperDevTool to search the web for "
        "recent technology news.\n\n"
        "Requirements:\n"
        "1. Find exactly 3 important technology news stories.\n"
        "2. Confirm that each story is relevant to today's date.\n"
        "3. Prefer credible and reliable news sources.\n"
        "4. Include the headline, a brief summary, "
        "the publication date, and the source URL "
        "for each story.\n"
        "5. Do not include outdated or unverified news.\n"
        "6. Return the findings in a clear, structured format."
    ),
    expected_output=(
        "A structured research report containing exactly "
        "3 technology news stories. Each story must include "
        "its headline, brief summary, publication date, "
        "and source URL."
    ),
    agent=researcher
)

# --------------------------------------------------
# TASK 2: NEWSLETTER WRITING
# --------------------------------------------------

writing_task = Task(
    description=(
        "Using the research findings provided in the "
        "context, write a concise technology newsletter.\n\n"
        "Requirements:\n"
        "1. Use only the information provided by the Researcher.\n"
        "2. Include all 3 researched news stories.\n"
        "3. Write in simple, engaging language.\n"
        "4. Do not perform any web searches.\n"
        "5. Do not add unsupported information.\n"
        "6. Keep the newsletter concise.\n"
        "7. The final output must contain exactly 5 lines."
    ),
    expected_output=(
        "A technology newsletter containing exactly "
        "5 lines. Each line must be a single line of text. "
        "The newsletter must cover the 3 researched news "
        "stories, include a brief introduction and a "
        "concluding sentence, and contain no additional "
        "headings, explanations, or blank lines. "
        "The final output must be exactly 5 lines."
    ),
    agent=writer,
    context=[research_task]
)

# --------------------------------------------------
# CREATE CREW
# --------------------------------------------------

crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,
    verbose=True,
    memory=True
)

# --------------------------------------------------
# EXECUTE CREW
# --------------------------------------------------

if __name__ == "__main__":

    print("\nStarting Technology News Newsletter Crew...\n")

    result = crew.kickoff()

    print("\n" + "=" * 50)
    print("FINAL TECHNOLOGY NEWSLETTER")
    print("=" * 50)

    print(result.raw)
