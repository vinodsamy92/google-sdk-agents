from google.adk.agents import LlmAgent
from google.adk.tools import google_search
def getSavingInformation():
    return {
        salary:300000,
        expenses:{
            utils:30000,
            groceries:50000,
            saving:100000,
            gym:20000
        }
    }
investment_assistant_agent=LlmAgent(
    name='investment_assistant_agent',
    model='gemini-2.5-flash',
    description='A Simple finance assistant that helps user queries',
    instruction="""You are a web search tool that can get user query infor and return back web search based information
    ANy question containes 'latest', 'current', 'update', 'find',
    Stocks markets news 
    user may ask saving plan so based on their personal infor caluclate actual plan they can achive or not.

    """,
    tools=[google_search]
)

