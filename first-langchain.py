from langchain_core.prompts import ChatPromptTemplate
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import LLMChain
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

#Initialize the Google Gemini LLM
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=os.getenv("GOOGLE_GEMINI_API_KEY"))  # Use the appropriate model name


def main():
    # print(demosimple1.__doc__)
    # demosimple1()
    print(demosimple2.__doc__)
    demosimple2()

def demosimple1():
    """Simple example of using LangChain with Google Gemini."""

    template = "What is the answer to the question: {question}?"
    prompt = PromptTemplate(
        input_variables=["question"],
        template=template
    )

    # langchain expression language 
    chain = prompt | llm
    
    # user question
    question = "What is the capital of France?"

    # Generate response
    response = chain.invoke({"question": question})
    print(f"Question: {question}")
    print(f"Response: {response}")


def demosimple2():
    """Simple example of using LangChain with Google Gemini using ChatPromptTemplate."""

    template = "What is the answer to the question: {question}?"
    prompt = ChatPromptTemplate.from_template(template)
    
    # Create a chain with the prompt and the LLM
    chain = prompt | llm

    # user question
    question = "What is the capital of France?"

    # Generate response
    response = chain.invoke({"question": question}).content
    print(f"Question: {question}")
    print(f"Response: {response}")


if __name__ == "__main__":
    main()