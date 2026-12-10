"""Multi-agent research team: Researcher -> Fact-Checker -> Writer (CrewAI)."""
import os
import re
import sys
from datetime import date
from pathlib import Path

from crewai import LLM, Agent, Crew, Process, Task
from dotenv import load_dotenv

from tools import read_webpage, web_search

load_dotenv()
llm = LLM(model=os.getenv("MODEL_NAME", "anthropic/claude-sonnet-5-5"), temperature=0.2)


def build_crew(topic: str) -> Crew:
    researcher = Agent(
        role="Senior Research Analyst",
        goal=f"Collect accurate, recent, well-sourced information about: {topic}",
        backstory="You search broadly, open the best sources and always keep the URLs.",
        tools=[web_search, read_webpage], llm=llm, verbose=True, max_iter=8,
    )
    checker = Agent(
        role="Fact Checker",
        goal="Find claims that are unsupported, outdated or contradictory and fix them.",
        backstory="You are sceptical. You verify key claims with a second source when possible.",
        tools=[web_search, read_webpage], llm=llm, verbose=True, max_iter=6,
    )
    writer = Agent(
        role="Technical Writer",
        goal="Turn verified notes into a clear, structured report for a beginner-to-intermediate reader.",
        backstory="You write concise reports with headings, key takeaways and a Sources section.",
        llm=llm, verbose=True,
    )

    research = Task(
        description=f"Research the topic '{topic}'. Gather 5-8 key facts with source URLs.",
        expected_output="Bullet list of facts, each followed by its source URL.",
        agent=researcher,
    )
    verify = Task(
        description="Review the research notes. Flag weak or unsupported claims and correct them.",
        expected_output="A cleaned list of verified facts with URLs and a short list of removed claims.",
        agent=checker, context=[research],
    )
    write = Task(
        description=f"Write a markdown report on '{topic}' using only the verified facts.",
        expected_output="Markdown report: Title, Summary, Key Findings, Sources.",
        agent=writer, context=[verify],
    )
    return Crew(agents=[researcher, checker, writer], tasks=[research, verify, write],
                process=Process.sequential, verbose=True)


if __name__ == "__main__":
    topic = " ".join(sys.argv[1:]) or "Agentic AI frameworks in 2026"
    result = build_crew(topic).kickoff()
    Path("reports").mkdir(exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:50]
    out = Path("reports") / f"{date.today()}-{slug}.md"
    out.write_text(str(result), encoding="utf-8")
    print(f"\nSaved report to {out}")
