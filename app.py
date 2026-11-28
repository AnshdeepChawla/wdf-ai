__import__('pysqlite3')
import sys
sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')
import anthropic
import chromadb
import os
import streamlit as st

client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

# Build the database ONCE and reuse it (not on every click)
@st.cache_resource
def setup_collection():
    chroma_client = chromadb.Client()
    collection = chroma_client.create_collection("wdf_docs")
    documents = []
    ids = []
    for filename in os.listdir("docs"):
        if filename.endswith(".txt"):
            with open(f"docs/{filename}", "r") as f:
                documents.append(f.read())
                ids.append(filename)
    collection.add(documents=documents, ids=ids)
    return collection

collection = setup_collection()

# Same answering logic as before
def answer_question(question):
    results = collection.query(query_texts=[question], n_results=3)
    retrieved_chunks = results["documents"][0]
    sources = results["ids"][0]
    context = "\n\n".join(retrieved_chunks)
    prompt = f"""Answer the question using only the information below.
If the answer isn't there, say you don't know.

Context:
{context}

Question: {question}"""
    message = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )
    answer = ""
    for block in message.content:
        if block.type == "text":
            answer = block.text
    return answer, sources

# --- The web interface ---
st.title("WDF Sales Assistant")
st.write("Total documents ",collection.count())
question = st.text_input("Ask a question about WDF products:")
if question:
    answer, sources = answer_question(question)
    st.write("### Answer")
    st.write(answer)
    st.write("**Sources:**", sources)
    
