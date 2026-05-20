import os
import shutil
import sys
from statyc.generate_page import generate_pages_recursive


def copy_r(src, dest):
    if not os.path.exists(dest):
        os.makedirs(dest)
    else:
        for name in os.listdir(dest):
            path = os.path.join(dest, name)
            if os.path.isdir(path):
                shutil.rmtree(path)
            else:
                os.remove(path)

    for name in os.listdir(src):
        src_path = os.path.join(src, name)
        dest_path = os.path.join(dest, name)
        if os.path.isdir(src_path):
            os.makedirs(dest_path, exist_ok=True)
            copy_r(src_path, dest_path)
        else:
            shutil.copy2(src_path, dest_path)


def main():
    if len(sys.argv) < 2:
        raise ValueError("base directory and path arguments are required")
    base_dir = sys.argv[1]
    base_path = "/"
    if len(sys.argv) > 2:
        base_path = sys.argv[2]
    src_dir = os.path.join(base_dir, "static")
    dest_dir = os.path.join(base_dir, "docs")
    copy_r(src_dir, dest_dir)
    print(src_dir, dest_dir)
    # generate_page("../content/index.md", "../template.html", "../public/index.html")
    generate_pages_recursive(
        os.path.join(base_dir, "content"),
        os.path.join(base_dir, "template.html"),
        dest_dir,
        base_path,
    )


if __name__ == "__main__":
    main()
