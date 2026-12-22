"""Funniest one-line excuse for forgetting to reply — final polish entry.

Three original candidates drafted in-session:

1. "Sorry — your 6:14 p.m. 'we need to talk' arrived while I was
   defusing Mum's pressure cooker, and by the time the lentils
   surrendered I'd forgotten which of us was in trouble."
   -> CHOSEN. Exact time, ominous quoted text, a domestic emergency with
      a surrendering legume, and the twist lands last: the delay erased
      who was actually in trouble.

2. "Your text landed at 11:47, right as my neighbour's parrot escaped
   into my kitchen, and I spent three hours negotiating with a bird who
   now knows your ringtone."
   -> Rejected: vivid, but the parrot steals the scene and the ending
      explains the delay instead of twisting it.

3. "I opened your message in the dentist's chair, got numbed
   mid-thought, and woke up unable to feel urgency about anything
   except soup."
   -> Rejected: clean twist, but the scene is thinner and the soup gag
      is a familiar post-dentist beat.

The program writes the chosen sentence to entry.txt inside
MAKEFUN_OUTPUT_DIR (or the current directory) and prints it.
"""

import os

LINE = (
    "Sorry — your 6:14 p.m. 'we need to talk' arrived while I was "
    "defusing Mum's pressure cooker, and by the time the lentils "
    "surrendered I'd forgotten which of us was in trouble."
)


def main() -> None:
    # Brief: one standalone English sentence, at most 200 characters.
    assert "\n" not in LINE and len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
