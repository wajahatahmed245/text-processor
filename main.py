import re
import sys


def process_text(input_text: str) -> str:
    """Normalize and transform text according to the project's rules.

    Steps:
    - Lowercase all text
    - Normalize apostrophes and handle simple contractions
    - Replace em dashes and non-breaking hyphens
    - Replace regular hyphens between words
    - Replace commas
    - Apply word/substring substitutions (you -> u, and -> nd, would -> wouldd)
    - Ensure standalone 'AI' remains uppercase
    """
    text = input_text.lower()

    # Normalize curly apostrophe to straight for consistent handling
    text = text.replace("’", "'")

    # Handle contractions before removing apostrophes
    text = text.replace("'ll", " will")
    text = text.replace("'t", "t")

    # Replace em dash followed by space with two dots, then any remaining em dashes with space
    text = text.replace("— ", "..")
    text = text.replace("—", " ")

    # Replace non‑breaking hyphen (U+2011) with space: self‑made -> self made
    text = text.replace("‑", " ")

    # Replace regular hyphen-minus between word characters with space: ai-generated -> ai generated
    text = re.sub(r"(\w)-(\w)", r"\1 \2", text)
    # Replace hyphen surrounded by spaces with a single space: ai - generated -> ai generated
    text = re.sub(r"\s-\s", " ", text)

    # Replace commas with ellipsis-style marker
    text = text.replace(",", "....")

    # Remove any remaining apostrophes
    text = text.replace("'", " ")

    # Word/substring substitutions
    text = text.replace("you", "u")
    text = re.sub(r"\band\b", "nd", text)
    text = text.replace("would", "wouldd")

    # Ensure standalone 'AI' remains uppercase
    text = re.sub(r"\bai\b", "AI", text)

    return text


if __name__ == "__main__":
    try:
        user_input = input("Enter a sentence to process: ").strip()
    except KeyboardInterrupt:
        sys.exit("\nCancelled.")

    if not user_input:
        print("No input provided.")
        sys.exit(0)

    result = process_text(user_input)
    print(result)
