import os

ENTRY = "My smart fridge updated overnight and locked the front door until I agreed to the new terms - I was held hostage by my own kitchen."

def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars, gate needs 1-159"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
