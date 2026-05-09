import streamlit as st
from groq import Groq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

st.set_page_config(page_title="AI Document Q&A")
st.title("AI-Powered Document Q&A System")
st.markdown("Ask any question about the document!")

@st.cache_resource
def load_system():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vectorstore = FAISS.load_local(
        r"C:\\Users\\lenovo\\Documents\\Python\\AI-Powered_Document_Question_Answering_System_using_Generative_AI\\faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )
    client = Groq(api_key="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")
    return vectorstore, client

vectorstore, client = load_system()

def answer_question(question):
    relevant_chunks = vectorstore.similarity_search(question, k=3)
    context = "\n\n".join([chunk.page_content for chunk in relevant_chunks])
    prompt = f"Answer the question based only on the context below.\n\nContext:\n{context}\n\nQuestion: {question}\n\nAnswer:"
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content, relevant_chunks

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if question := st.chat_input("Ask a question..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer, chunks = answer_question(question)
        st.write(answer)
        with st.expander("View source context"):
            for i, chunk in enumerate(chunks):
                st.markdown(f"**Chunk {i+1}:**")
                st.write(chunk.page_content)
                st.divider()
    st.session_state.messages.append({"role": "assistant", "content": answer})
