# The Hundred-Play Pitch Jam (make.fun)
# Gate: /output/entry.txt is UTF-8 text of 1 to 800 characters
# (and within 120 words): exactly four lines - Name, Hook,
# Core loop, Why replay. Judged replayability first, then
# originality, clarity, and how buildable it is as a small game.
# Draft basis: the replay engine is the twist - the bank learns
# from your last escape, so no two runs share a solution.

import os

ENTRY = "Name: One-Minute Heist\nHook: Rob a tiny bank in exactly 60 seconds, where every guard, laser and vault is rebuilt overnight from your last escape.\nCore loop: In the first 30 seconds you case the floor, tag two cameras, grab one bag, then choose: slip out quiet or trip the alarm for double loot at double speed.\nWhy replay: Each run reshuffles the vault, and your cleanest escape route becomes tomorrow's new security - the bank literally learns from you, so a route never works twice."


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
