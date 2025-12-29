from llama_cpp import Llama

model_path = "models/tinyllama-1.1b-chat-v1.0.Q2_K.gguf"
llm = Llama(model_path=model_path)

while True:
    prompt = input(">> ")
    if prompt.lower() in ["exit", "quit"]:
        break
    response = llm(prompt)
    print(response['choices'][0]['text'])
