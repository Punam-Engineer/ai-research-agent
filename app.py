from agent import run_agent

print("AI Research Agent Started")
print("Type 'exit' to quit")

while True:

    user_input = input("\nAsk: ")

    if user_input.lower() == "exit":
        break

    answer = run_agent(user_input)

    print("\nAgent:")
    print(answer)