import anthropic

client = anthropic.Anthropic()

# 1. Read the document from the file
with open("usps.txt", "r") as f:
    document = f.read()

# 2. The question we want answered
question = "Who is the CEO of WDF?"

# 3. Build a prompt: give Claude the document AND the question
prompt = f"""Answer the question using only the information below.
If the answer isn't in the document, say you don't know.

Document:
{document}

Question: {question}"""

# 4. Send it to Claude
message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=300,
    messages=[{"role": "user", "content": prompt}]
)

# 5. Print the answer
print(message.content[0].text)