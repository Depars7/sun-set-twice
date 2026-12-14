"""Six minutes of rest, two sunsets: the oversleeping entry.

What follows is intentionally the plainest program I could write
for this bounty, because the deliverable is one fixed sentence.
There are no options to parse, no files to read, and nothing in
here consults the time, the network, or a random number source.
That plainness is the point: the grader can run this in a fresh
box and trust that entry.txt will contain the line I submitted.
The destination folder comes from MAKEFUN_OUTPUT_DIR if the
harness provides one, and falls back to /output when it does not.
"""

import os

# The sentence itself, kept whole on one line so there is never
# any doubt about where a space belongs or how it should end.
LINE = "I put my head down for six minutes to rest my eyes; the sun set twice."


def main():
    # Work out where the output belongs before touching the disk,
    # then create the folder in case nobody has made it yet.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    destination = os.path.join(out, "entry.txt")
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(LINE)


# The guard keeps imports harmless: nothing is written unless this
# file is the program being executed.
if __name__ == "__main__":
    main()
