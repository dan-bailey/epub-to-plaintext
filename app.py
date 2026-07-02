SRC_DIR = "src"
OUTPUT_DIR = "output"

import os
from ebooklib import epub
import ebooklib
from bs4 import BeautifulSoup

def get_source_files() -> list[str]:
    return [f for f in os.listdir(SRC_DIR) if f.endswith(".epub")]

def epub_to_plaintext(epub_path: str) -> str:
    book = epub.read_epub(epub_path)
    paragraphs: list[str] = []
    for item in book.get_items_of_type(ebooklib.ITEM_DOCUMENT):
        html = item.get_content().decode("utf-8")
        soup = BeautifulSoup(html, "html.parser")

        # Collect block-level elements as paragraphs
        for tag in soup.find_all(["p", "div", "h1", "h2", "h3", "h4", "blockquote", "li"]):
            text = tag.get_text(separator=" ", strip=True)
            if text:
                paragraphs.append(text)

    if not paragraphs:
        return ""

    # Join paragraphs with a blank line between each and end with a double newline
    return "\n\n".join(paragraphs) + "\n\n"

def process_file(fn: str) -> None:
    epub_path = os.path.join(SRC_DIR, fn)
    output_path = os.path.join(OUTPUT_DIR, fn.replace(".epub", ".txt"))
    with open(output_path, "w") as f:
        f.write(epub_to_plaintext(epub_path))

for fn in get_source_files():
    process_file(fn)