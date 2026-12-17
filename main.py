import os

# Prompt engineering, translated for grandma in one sentence.
ENTRY = """Grandma, I'm a prompt engineer: I get paid to ask a very smart robot questions politely, then apologize when it answers like a drunk encyclopedia."""
LIMIT = 200

assert 1 <= len(ENTRY) <= LIMIT
assert len(ENTRY.split()) <= 25
assert "\n" not in ENTRY
assert ENTRY.count(".") == 1

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
