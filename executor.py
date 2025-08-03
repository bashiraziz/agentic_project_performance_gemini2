from agents.project_agent import ProjectAgent

class AgentExecutor:
    def __init__(self):
        self.agent = ProjectAgent()

    def run(self, question, dataframe):
        return self.agent.run(question, dataframe)