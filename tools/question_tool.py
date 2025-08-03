from dotenv import load_dotenv
class QuestionTool:
    def __init__(self):
        from openai import OpenAI
        import os
        load_dotenv()
        GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
        self.client = OpenAI(
            api_key=(GEMINI_API_KEY),
            base_url="https://generativelanguage.googleapis.com/v1beta"
        )

    def can_handle(self, question):
        return True  # Accept anything as fallback (optional: never even call this)
    
    def handle(self, question, df):
        prompt = f"""You are a project analyst. Using the following dataset, answer the question directly:
{df.head(50).to_markdown(index=False)}
Question: {question}
When asked to list projects for the requested metrics, always list one project per row and when helpful the header row as well.
"""
        try:
            response = self.client.chat.completions.create(
                model="gemini-2.0-flash",
                messages=[{"role": "user", "content": prompt}]
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"❌ API error: {e}"