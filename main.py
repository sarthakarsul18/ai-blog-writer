from crewai import Crew
from agents import researcher, writer, editor
from task import create_tasks

topic = input(
    "\nEnter Blog Topic: "
)

tasks = create_tasks(topic)

crew = Crew(
    agents = [researcher,writer,editor],
    tasks=tasks,
    verbose=True
)


result = crew.kickoff()

print("\n")
print("=" * 60)
print("FINAL BLOG")
print("=" * 60)

print(result)




with open(
    "blog.md",
    "w",
    encoding="utf-8"
) as file:

    file.write(str(result))


print("\nBlog saved as blog.md")