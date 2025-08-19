# This program is intended to create a Chatbot that accesses a FAISS Vector database that contains a large HR website 
# with tons of HR policies, practices and domain knowledge. The ChatBot will give the user the ability to query on any 
# HR related information in a conversation form with conversational meory like Chat GPT. 
# The UI of the Chat Bot is done using the Streamlit Library.

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import ConversationalRetrievalChain
from langchain_community.vectorstores import FAISS
import os
import streamlit as st
from dotenv import load_dotenv
load_dotenv()

def query(question, chat_history):
    """
    This function does the following:
    1. Receives two parameters - 'question' - a string and 'chat_history' - a Python List of tuples containing accumulating question-answer pairs    
    2. Load the local FAISS database where the entire website is stored as Embedding vectors
    3. Create a ConversationalBufferMemory object wth 'chat_history'
    4. Create a ConversationalRetrievalChain object with the FAISS DB as the Retriever (LLM lets us create Reriever objects against data stores)
    5. Invoke the Retriever object with the Query and Chat History
    6. Returns the response
    """
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    new_db = FAISS.load_local("faiss_index", embeddings,allow_dangerous_deserialization=True)  # Load the FAISS index from the local directory
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=os.getenv("GOOGLE_GEMINI_API_KEY"))  # Use the appropriate model name

    # Initialize a ConversationalRetrievalChain
    query = ConversationalRetrievalChain.from_llm(
        llm=llm, 
        retriever=new_db.as_retriever(), 
        return_source_documents=True)
    # Invoke the Chain with
    return query.invoke({"question": question, "chat_history": chat_history})


def show_ui():
    """
    This function does the following:
    1. Implements the Streamlim UI
    2. Implements two session_state vatiables - 'messages' - to contain the accumulating Questions and Answers to be displayed on the UI and
       'chat_history' - the accumulating question-answer pairs as a List of Tuples to be served to the Retriever object as chat_history
    3. For each user query, the response is obtained by invoking the 'query' function and the chat histories are byilt up   
    """
    st.title("Yours Truly Human Resources Chatbot")  
    st.image(os.path.join(os.getcwd(), "demo.jpg"), width=1000)
    st.subheader("Please enter your HR Query ")
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
        st.session_state.chat_history = []

    # Display chat messages from history on app rerun
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Accept user input
    if prompt := st.chat_input("Enter your HR Policy related Query: "):
        # Invoke the function with the Retriver with chat history and display responses in chat container in question-answer pairs 
        with st.spinner("Working on your query...."):     
            response = query(question=prompt, chat_history=st.session_state.chat_history)            
            with st.chat_message("user"):
                st.markdown(prompt)
            with st.chat_message("assistant"):
                st.markdown(response["answer"])    

            # Append user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})
            st.session_state.messages.append({"role": "assistant", "content": response["answer"]})
            st.session_state.chat_history.extend([(prompt, response["answer"])])

# Program Entry.....
if __name__ == "__main__":
    show_ui() 
    