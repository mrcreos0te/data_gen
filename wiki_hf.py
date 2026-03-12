import os
import re
import pandas as pd
from datasets import load_dataset

# --- Configuration ---
SAVE_DIR = "physics_articles_simple"
PETSCAN_CSV = "petscan.csv"

# 1. Ensure the directory exists
if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)

# 2. Load your PetScan IDs
# 'header=None' tells pandas to treat the first row as data.
# 'names' allows us to assign a label manually for easy access.
physics_metadata = pd.read_csv(PETSCAN_CSV, header=None, names=['id', 'namespace', 'title', 'length'])

# Convert the 'id' column to a set of strings
# We use .iloc[:, 0] just in case the format varies, ensuring we hit the first column.
physics_ids = set(physics_metadata.iloc[:, 0].astype(str))

print(f"Loaded {len(physics_ids)} unique Physics IDs.")

# 3. Load Wikipedia
ds = load_dataset("wikimedia/wikipedia", "20231101.simple", split="train", streaming=True)

# 4. Filter
physics_only_ds = ds.filter(lambda x: str(x['id']) in physics_ids)

def clean_filename(title):
    """Removes characters that are illegal in file names."""
    return re.sub(r'[\\/*?:"<>|]', "", title).replace(" ", "_")

# 5. Save loop
print(f"Starting save process to {SAVE_DIR}...")

count = 0
for article in physics_only_ds:
    # Use title for filename, but fallback to ID if title is messy
    safe_title = clean_filename(article['title'])
    file_name = f"{safe_title}_{article['id']}.txt"
    file_path = os.path.join(SAVE_DIR, file_name)
    
    # Save the content
    with open(file_path, "w", encoding="utf-8") as f:
        # We include the title at the top to give the model context
        f.write(f"Title: {article['title']}\n\n")
        f.write(article['text'])
    
    count += 1
    if count % 100 == 0:
        print(f"Saved {count} articles...")

print(f"Done! Total articles saved: {count}")