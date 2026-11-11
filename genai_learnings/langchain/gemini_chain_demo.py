
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatGoogleGenerativeAI(
    model="gemini-flash-lite-latest",
    temperature=0,
    timeout=30,
    max_retries=1
)

prompt_template = ChatPromptTemplate.from_template(
    "Explain {topic} to a {level} learner. "
    "Give exactly {number} examples."
)

chain = prompt_template | llm | StrOutputParser()

response = chain.invoke({
    "topic": "tokenization",
    "level": "beginner",
    "number": 2
})

print(response)
