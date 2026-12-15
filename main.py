# SPDX-License-Identifier: MIT
"""One Line, Real Pain: Deploying on a Friday — make.fun micro entry."""

ENTRY = "I pushed to prod on Friday and now my weekend plans are just the incident channel with better snacks."

# Gate guard: TEXT entry, single line, 1-140 chars, not only whitespace.
assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
assert ENTRY.strip(), "entry must not be only whitespace"


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local run outside the judging sandbox: /output may not exist.
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
