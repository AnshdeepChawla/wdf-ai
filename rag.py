import anthropic
import chromadb
import os

client = anthropic.Anthropic()

# --- Set up the database (happens once, at startup) ---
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

# --- A function that answers ONE question ---
def answer_question(question):
    results = collection.query(query_texts=[question], n_results=2)
    retrieved_chunks = results["documents"][0]
    sources = results["ids"][0]            # the filenames of the matched docs

    context = "\n\n".join(retrieved_chunks)

    prompt = f"""Answer the question using only the information below.
If the answer isn't there, say you don't know.

Context:
{context}

Question: {question}"""

    message = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}]
    )

    answer = ""
    for block in message.content:
        if block.type == "text":
            answer = block.text

    return answer, sources        # hand back TWO things

# --- Keep asking questions until the user types 'quit' ---
while True:
    question = input("\nAsk a question (or type 'quit'): ")
    if question == "quit":
        break
    answer, sources = answer_question(question)
    print("\nAnswer:", answer)
    print("Sources:", sources)