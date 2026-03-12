import os
import time
import random
import requests
from requests.adapters import HTTPAdapter
from urllib3.util import Retry
import wikipediaapi

def apply_retry_strategy(session):
    """Injects retry logic into an existing session."""
    retries = Retry(
        total=5,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"]
    )
    adapter = HTTPAdapter(max_retries=retries)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session

# 1. Initialize simply
USER_AGENT = 'WikiDownloaderBot/1.0 (jan.skrpk@gmail.com)'
wiki = wikipediaapi.Wikipedia(
    user_agent=USER_AGENT,
    language='en',
    extract_format=wikipediaapi.ExtractFormat.WIKI
)

# 2. Apply our custom retry strategy to the library's internal session
apply_retry_strategy(wiki._session)

def is_high_quality(text, min_chars=1500, min_ratio=40):
    if len(text) < min_chars:
        return False
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    if not lines:
        return False
    avg_ratio = len(text) / len(lines)
    return avg_ratio >= min_ratio

def save_filtered_articles(category_name, n_limit=10, min_ratio=80, max_depth=1):
    output_dir = 'wiki-articles-biology'
    os.makedirs(output_dir, exist_ok=True)

    saved_count = 0
    visited_pages = set()

    def walk_category(category, current_depth):
        nonlocal saved_count
        
        if saved_count >= n_limit or current_depth > max_depth:
            return

        print(f"\n--- 📂 Entering: {category.title} (Depth: {current_depth}) ---")
        
        try:
            # This triggers the API call
            members = category.categorymembers
        except Exception as e:
            print(f"❌ Error accessing {category.title}: {e}")
            return

        for title, page in members.items():
            if saved_count >= n_limit:
                break
            
            if title in visited_pages:
                continue
            visited_pages.add(title)

            # Namespace 0 is standard Articles
            if page.ns == wikipediaapi.Namespace.MAIN:
                content = page.text
                lines = [l for l in content.split('\n') if l.strip()]
                ratio = len(content) / len(lines) if lines else 0

                if is_high_quality(content, min_ratio=min_ratio):
                    # Clean filename for Windows
                    clean_title = "".join(c for c in title if c.isalnum() or c == ' ').strip()
                    file_path = os.path.join(output_dir, f"{clean_title}.txt")
                    
                    with open(file_path, "w", encoding="utf-8") as f:
                        f.write(content)
                    
                    saved_count += 1
                    print(f"✅ [{saved_count}] Saved: {title} (Ratio: {ratio:.1f})")
                else:
                    print(f"➖ Skipped: {title} (Ratio: {ratio:.1f})")

                # Randomized delay to be a "good citizen"
                time.sleep(random.uniform(1.0, 2.0))

            # Namespace 14 is Categories
            elif page.ns == wikipediaapi.Namespace.CATEGORY and current_depth < max_depth:
                walk_category(page, current_depth + 1)

    root_cat = wiki.page(f"Category:{category_name}")
    walk_category(root_cat, 0)
    print(f"\nDone! Total articles saved: {saved_count}")

if __name__ == "__main__":
    # Starting with a more reasonable ratio (80) to ensure you see results
    save_filtered_articles("Biology", n_limit=30000, min_ratio=80, max_depth=4)