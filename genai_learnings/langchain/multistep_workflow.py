
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

analysis_prompt = ChatPromptTemplate.from_template(
    """
    Analyze this customer complaint:
    {complaint}

    Identify:
    1. The main issues
    2. The overall sentiment

    Keep your answer concise.
    """
)

analysis_chain = analysis_prompt | llm | StrOutputParser()

reply_prompt = ChatPromptTemplate.from_template(
    """
    You are a customer-support representative.

    Customer complaint:
    {complaint}

    Complaint analysis:
    {analysis}

    Write a polite and empathetic response.
    Do not claim that a refund or replacement has been approved.
    """
)

reply_chain = reply_prompt | llm | StrOutputParser()

complaint = (
    "My keyboard arrived three days late, "
    "and the box was damaged."
)

analysis = analysis_chain.invoke({
    "complaint": complaint
})

print("COMPLAINT ANALYSIS:")
print(analysis)

reply = reply_chain.invoke({
    "complaint": complaint,
    "analysis": analysis
})

print("\nCUSTOMER SUPPORT REPLY:")
print(reply)
