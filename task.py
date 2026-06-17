from crewai import Task

from agents import researcher, writer, editor

def create_tasks(topic):

    # =====================================
    # TASK 1
    # =====================================
    # Research Task

    research_task = Task(

        description=f"""
        Research the topic:

        {topic}

        Find:

        1. Introduction
        2. Main concepts
        3. Benefits
        4. Challenges
        5. Future trends

        Provide detailed notes.
        """,

        expected_output="""
        Detailed research notes.
        """,

        agent=researcher
    )



    # =====================================
    # TASK 2
    # =====================================
    # Writing Task

    writing_task = Task(

        description=f"""
        Using the research,
        write a detailed blog on:

        {topic}

        Requirements:

        - Minimum 700 words
        - Easy language
        - Use headings
        - Use examples
        - Beginner friendly
        """,

        expected_output="""
        Complete blog article.
        """,

        agent=writer
    )



    # =====================================
    # TASK 3
    # =====================================
    # Editing Task

    editing_task = Task(

        description="""
        Review the article.

        Fix:

        - Grammar
        - Readability
        - Formatting
        - Flow

        Make it publication ready.
        """,

        expected_output="""
        Final polished article.
        """,

        agent=editor
    )

    return [
        research_task,
        writing_task,
        editing_task
    ]