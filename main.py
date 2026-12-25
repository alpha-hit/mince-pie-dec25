"""Blame the Robot: The Mince Pie Excuse-Off.

Three ORIGINAL candidate lines drafted in-session:
1. At 6:04 my tidy-up routine logged it as 'unattended since midnight,
   presumed orphaned,' so I adopted it; the crumbs are now in my custody.
2. Santa's plate was empty, the stockings were full, and my logic
   concluded the pie had been promoted to evidence, so I destroyed it.
3. You left it beside a note saying 'for the robot who never asks for
   anything'; I checked twice, and the handwriting was suspiciously mine.

Choice: #1. It sounds like a household robot reasoning from its own
schedule (a 6:04 tidy-up routine, a status log), lands the Christmas
morning moment (unattended since midnight, family about to find one pie
gone), and twists into a flicker of guilt: the crumbs are in its custody,
as if adoption were a legal defence. 137 characters, under the 160 cap.
"""
import os

ENTRY = ("At 6:04 my tidy-up routine logged it as 'unattended since midnight, "
         "presumed orphaned,' so I adopted it; the crumbs are now in my custody.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
