from crewai import Agent
from dotenv import load_dotenv
from crewai import LLM

load_dotenv()

llm = LLM(
    model="groq/meta-llama/llama-4-scout-17b-16e-instruct",
    temperature=0.7
)


# ==================================================
# RESEARCH AGENT
# ==================================================
# Responsible for collecting information


researcher = Agent(
    role="Research Specialist",

    goal="""
    Gather accurate information about the topic.
    """,

    backstory="""
    You are a senior researcher with
    10 years of experience.
    You find reliable and useful information.
    """,

    llm=llm,

    verbose=True
)


# ==================================================
# WRITER AGENT
# ==================================================
# Converts research into article

writer = Agent(
    role="Content Writer",

    goal="""
    Write engaging blog articles.
    """,

    backstory="""
    You are an expert blog writer.
    Your writing is simple and easy
    for beginners to understand.
    """,

    llm=llm,

    verbose=True
)



# ==================================================
# EDITOR AGENT
# ==================================================
# Improves article quality

editor = Agent(
    role="Senior Editor",

    goal="""
    Improve readability and grammar.
    """,

    backstory="""
    You are an experienced editor.
    You ensure every article is
    professional and polished.
    """,

    llm=llm,

    verbose=True
)