from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.tools import Tool
from langchain_experimental.utilities import PythonREPL  # tiny utility

# 1) Base LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

# 2) Tools
web_search = DuckDuckGoSearchRun()

python_repl = PythonREPL()
python_tool = Tool(
    name="python_repl",
    func=python_repl.run,
    description="Execute Python code. Use for calculations, parsing text, quick snippets."
)

tools = [web_search, python_tool]

# 3) Agent (ReAct)
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,  # <- param name is 'agent' in this version
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=6,
)

def run_agent(query: str) -> str:
    return agent.run(query)
