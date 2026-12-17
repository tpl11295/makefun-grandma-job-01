# Explain Your Job to Grandma in One Line — specific-number detail mechanism.
# A grandma-known job (app designer) + one absurdly precise number
# (three millimetres) + a kitchen-table payoff everyone has lived through
# (strangers swearing at their phones). Job stays recognisable once the
# joke is told; no jargon, plain words, one sentence.
# Gate check: 133 characters (1-200), 22 words (at most 25), one sentence.
import os

TEXT = "I'm an app designer, Grandma: I move the checkout button three millimetres left so a million strangers stop swearing at their phones."

assert 1 <= len(TEXT) <= 200, f"entry must be 1-200 chars, got {len(TEXT)}"
assert len(TEXT.split()) <= 25, f"entry must be at most 25 words, got {len(TEXT.split())}"
assert TEXT.count(".") == 1 and TEXT.endswith("."), "entry must be a single sentence"
assert TEXT.startswith("I'm an app designer, Grandma:"), "entry must address Grandma by name and name the job up front"
assert "three millimetres" in TEXT, "entry must keep the specific-number detail that carries the joke"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(f"Wrote entry.txt, {len(TEXT)} chars, {len(TEXT.split())} words")
