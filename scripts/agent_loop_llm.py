from llm_wrapper import complete
from agent_loop import planner, tool_math

def main():
    tests = ["What is 21*13?", "Write a haiku about clouds."]
    for t in tests:
        action, payload = planner(t)
        if action == "math":
            out = tool_math(payload)
        else:
            out = complete(t)
        print(f"Q: {t}\nA: {out}\n---")

if __name__ == "__main__":
    main()
