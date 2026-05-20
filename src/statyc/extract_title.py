def extract_title(markdown):
    for line in markdown.splitlines():
        line = line.strip()
        if line.startswith("# "):  # single H1 header
            return line[2:].strip()  # remove "# " and trim whitespace
    raise Exception("No H1 header found")
