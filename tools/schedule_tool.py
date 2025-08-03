from datetime import datetime
import pandas as pd

class ScheduleTool:
    def __init__(self):
        self.name = "ScheduleTool"
        self.description = "Computes actual and remaining days from StartDate and EndDate"

    def can_handle(self, question):
        return "remaining days" in question.lower() or "actual days" in question.lower()

    def handle(self, question, df):
        today = datetime.today().date()
        df = df.copy()
        df['StartDate'] = pd.to_datetime(df['StartDate']).dt.date
        df['EndDate'] = pd.to_datetime(df['EndDate']).dt.date
        df['ActualDays'] = (today - df['StartDate']).apply(lambda x: max(x.days, 0))
        df['RemainingDays'] = (df['EndDate'] - today).apply(lambda x: max(x.days, 0))
        return df[['ProjectID', 'ProjectName', 'ActualDays', 'RemainingDays']].head(10).to_markdown(index=False)