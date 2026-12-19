import ollama

model_name = "qwen2.5:3b"

prompts = [
    "Expalin python",
    (
        "Explain python to abegineer in three sentences"
        "include one simple example"
    )
]

for index, prompt_text in enumerate(prompts, start=1):
    print(f"\n{'='*15} Prompt {index} {'='*15}\n")
    print("prompt: "+ prompt_text)

    response = ollama.chat(
        model = model_name,
        messages = [
            {
                "role": "User",
                "content":prompt_text,
            }
        ]
    )

    print('\n model response')
    print(response["message"]["content"])