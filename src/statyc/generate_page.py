from statyc.markdown_blocks import markdown_to_html_node
from statyc.extract_title import extract_title
import os

from pathlib import Path


def generate_page(from_path, template_path, dest_path, base_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, "r") as file:
        from_file = file.read()
    with open(template_path, "r") as file:
        template_file = file.read()
    node = markdown_to_html_node(from_file)
    html = node.to_html()
    title = extract_title(from_file)
    rendered_html = (
        template_file.replace("{{ Title }}", title)
        .replace("{{ Content }}", html)
        .replace('href="/', f'href="{base_path}')
        .replace('src="/', f'src="{base_path}')
    )

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(rendered_html)


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, base_path):
    root = Path(dir_path_content)
    dest_root = Path(dest_dir_path)
    template = Path(template_path)

    for entry in root.rglob("*.md"):
        relative = entry.relative_to(root)
        dest_path = dest_root / relative.with_suffix(".html")
        generate_page(entry, template, dest_path, base_path)
