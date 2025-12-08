from openai import OpenAI

# Initialize client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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",
)

# Read the transcript
with open("C:/Users/ansle/Downloads/EE1301/EE1301_Final_Project/transcript.txt", "r", encoding="utf-8") as f:
    transcript = f.read()

# Prompt user for input
user_prompt = input("Enter Prompt: ")

# Combine transcript with user prompt
full_prompt = f"Here is the transcript:\n\n{transcript}\n\nYour task: {user_prompt}"


# Call the model
completion = client.chat.completions.create(
    extra_headers={
        "HTTP-Referer": "https://example.com",  # Optional
        "X-Title": "EE1301 Project",           # Optional
    },
    model="meta-llama/llama-3.2-3b-instruct:free",
    messages=[
        {
            "role": "user",
            "content": full_prompt
        }
    ]
)

# Print model's interpretation
print(completion.choices[0].message.content)