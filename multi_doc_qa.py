import anthropic
import os

client = anthropic.Anthropic()

# 1. Read ALL text files from the "docs" folder
all_text = ""
for filename in os.listdir("docs"):
    if filename.endswith(".txt"):
        with open(f"docs/{filename}", "r") as f:
            all_text += f"\n\n--- {filename} ---\n"
            all_text += f.read()

# 2. The question
question = "What glass options and warranty do you offer?"

# 3. Build the prompt with all documents combined
prompt = f"""Answer the question using only the information below.
If the answer isn't in the documents, say you don't know.

Documents:
{all_text}

Question: {question}"""

# 4. Ask Claude
message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=300,
    messages=[{"role": "user", "content": prompt}]
)

# The reply can contain several blocks (e.g. a thinking block + a text block).
# Loop through and print only the text one.
for block in message.content:
    if block.type == "text":
        print(block.text)