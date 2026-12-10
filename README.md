# Multi-Agent Research Crew (CrewAI)

Three specialised agents collaborate to produce a sourced research report:
**Researcher** (searches and reads pages) -> **Fact-Checker** (verifies claims) -> **Writer** (markdown report).

Key ideas: role-based agents, custom tools with error handling, task context passing, sequential process.

## Run
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # add ANTHROPIC_API_KEY
python crew.py "Top AI agent frameworks for beginners"
```
Reports are saved in `reports/`.

## Ideas to extend
Add a Streamlit UI, hierarchical process with a manager agent, CrewAI memory, or a Notion/Gmail delivery tool.
