import os
from datasets import load_dataset

# relative folder
output_dir = "realnews_txt"
os.makedirs(output_dir, exist_ok=True)

output_file = os.path.join(output_dir, "realnews.txt")

dataset = load_dataset(
    "Hieuman/realnews-doc",
    split="train",
    streaming=True
)

max_docs = 25000000  # limit number of documents written

with open(output_file, "a", encoding="utf-8") as f:
    for i, row in enumerate(dataset):
        if i >= max_docs:
            break

        text = row["fullText"]
        if text:
            text_clean = text.replace("\n", " ").strip()
            f.write(text_clean + "\n<|endoftext|>\n")