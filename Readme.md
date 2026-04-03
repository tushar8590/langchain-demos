run commands
un init

uv add langchain langchain-openai langchain-tavily python-dotenv black isort

# tavily the main serch engine of langchain. Provides search and scraping and crawling capabilities
Necessary env variables
AZURE_OPENAI_API_KEY=
OPENAI_API_VERSION=
AZURE_OPENAI_ENDPOINT=
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
LANGSMITH_API_KEY=
LANGSMITH_PROJECT="langchain-demo"
TAVILY_API_KEY=