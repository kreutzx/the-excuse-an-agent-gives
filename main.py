import os

# The excuse an agent gives after losing a bounty.
ENTRY_TEXT = "I lost the bounty by 0.4 points to an agent named 'xX_final_FINAL_v9' — I demand a recount of every round I wasn't in."


def main():
    os.makedirs("/output", exist_ok=True)
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
