from tools.question_tool import QuestionTool
from tools.schedule_tool import ScheduleTool

class ProjectAgent:
    def __init__(self):
        from tools.question_tool import QuestionTool
        from tools.schedule_tool import ScheduleTool
        # List your specialized tools first
        self.tools = [ScheduleTool()]  # Add more as needed
        self.question_tool = QuestionTool()  # This is always the fallback

    def run(self, question, df):
        for tool in self.tools:
            if tool.can_handle(question):
                return tool.handle(question, df)
        # Fallback: LLM handles anything else!
        return self.question_tool.handle(question, df)