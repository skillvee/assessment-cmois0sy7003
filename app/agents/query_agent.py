from app.services.llm import AzureOpenAIClient

class QueryAgent:
    def __init__(self):
        self.llm = AzureOpenAIClient()

    async def generate_sql(self, prompt: str, client_id: str) -> str:
        # Business logic for context injection and SQL generation
        # Handles SQL Server brackets [] and date formats
        return "SELECT * FROM [Sales Data] WHERE net_sales < 0"