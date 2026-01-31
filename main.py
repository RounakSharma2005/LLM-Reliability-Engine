import json
from core.policy import decide_query_policy


def main():
    print("LLM Reliability & Refusal Engine")
    print("-" * 40)

    query = input("Enter query: ").strip()

    if not query:
        print("Error: empty query provided.")
        return

    result = decide_query_policy(query)

    print("\nDecision:")
    print(result["decision"])

    print("\nReasons:")
    if result["reasons"]:
        for r in result["reasons"]:
            print(f"- {r}")
    else:
        print("- None")

    print("\nScores:")
    print(json.dumps(result["scores"], indent=2))


if __name__ == "__main__":
    main()
