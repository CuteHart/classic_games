import shutil
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

# Folders
SOURCE_DIR = Path("source")
OUTPUT_DIR = Path("docs")
ASSET_FOLDERS = ["css", "images", "js"]

def build_site():
    # 1. Start fresh so deleted pages don't linger in docs/
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir()

    # 2. Set up Jinja2 template engine
    env = Environment(loader=FileSystemLoader(SOURCE_DIR))

    # 3. Build every HTML page in source/ (skipping _base.html or base.html)
    for html_file in SOURCE_DIR.glob("*.html"):
        if html_file.name in ["base.html", "_base.html"]:
            continue
        template = env.get_template(html_file.name)
        rendered_html = template.render()

        destination = OUTPUT_DIR / html_file.name
        destination.write_text(rendered_html, encoding="utf-8")
        print(f"Built page: {destination}")

    # 4. Copy any standalone CSS files directly in source/
    for css_file in SOURCE_DIR.glob("*.css"):
        shutil.copy2(css_file, OUTPUT_DIR / css_file.name)
        print(f"Copied stylesheet: {OUTPUT_DIR / css_file.name}")

    # 5. Copy static asset folders (images, JS, etc.) if they exist
    for folder in ASSET_FOLDERS:
        src_folder = SOURCE_DIR / folder
        if src_folder.exists():
            shutil.copytree(src_folder, OUTPUT_DIR / folder)
            print(f"Copied assets: {OUTPUT_DIR / folder}")

if __name__ == "__main__":
    build_site()
