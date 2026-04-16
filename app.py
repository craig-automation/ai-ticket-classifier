from openai import OpenAI

client = OpenAI()

ticket = input("Enter ticket: ")

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {
            "role": "system",
            "content": "You are a support assistant. Always respond EXACTLY in this format:\nCategory: <category>\nPriority: <low|medium|high>\nDraft Reply: <reply>"
        },
        {
            "role": "user",
            "content": ticket
        }
    ]
)

print("\nSupport Ticket:")
print(ticket)
print("\nAI Result:")
print(response.choices[0].message.content)

with open("output.txt", "w") as f:
    f.write("Support Ticket:\n")
    f.write(ticket + "\n\n")
    f.write("AI Result:\n")
    f.write(response.choices[0].message.content)