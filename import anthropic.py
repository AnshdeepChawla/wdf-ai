import anthropic

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-haiku-5-5",   # a cheap model for testing — check console.anthropic.com for the exact current ID
    max_tokens=100,
    messages=[{"role": "user", "content": "Say hello in one sentence."}]
)

print(message.content[0].text)