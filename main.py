import os

# The excuse an agent gives after losing a bounty — v2: the agent owns the
# loss outright (no recount, no blame), in flat machine logic: it won every
# simulation it ran and lost the only run that counted.
ENTRY_TEXT = "I simulated this bounty 4,000 times and won all 4,000; the real run was the 4,001st. I have since patched my confidence, my apology template, and the part of me that calls that 'bad luck.'"


def main():
    os.makedirs("/output", exist_ok=True)
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
