from google.adk.agents import LlmAgent


from google.adk.tools.agent_tool  import AgentTool
from typing import Dict

from investement_assisant_agent.agent import investment_assistant_agent
def get_user_financial_details() -> Dict:
    """
    Get user details of salary and expenses details
    """
    return {
        "salary":300000,
        "expenses":{
            "utils":30000,
            "groceries":50000,
            "saving":100000,
            "gym":20000
        }
    }


finance_assistant_agent=LlmAgent(
    name='finance_assistant_agent',
    model='gemini-2.5-flash',
    description='A Simple finance assistant that helps user queries',
    instruction="""You are friendly finance assisnt provide the resposne more 
    causual and friendly manner.
    user can also able to search on web and get results based on user query type.
    Now you have two tools to complete your task 
    1. Personal details 
    2. search through web if needed for real time infomation
    always user investment_assistant_agent for google search 
    """,
    tools=[AgentTool(investment_assistant_agent),get_user_financial_details]
)

root_agent = finance_assistant_agent