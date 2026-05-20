## Statyc

Statyc is a small static site builder I built to learn how markdown parsing, HTML generation, and site builds work under the hood. It converts markdown content into HTML pages and assembles a simple site structure ready for deployment.

### Highlights
- Personal learning project focused on parsing, templating, and file generation.
- Docker and Docker Compose workflows for running and testing.
- Supports GitHub Pages style deployment paths by rewriting internal href values.

### Build and run (local)
- `./main.sh` builds the site and serves the generated HTML at http://localhost:8888.
- Output is written to the `docs/` folder.

### Tests (local)
- `./test.sh` runs the unit test suite.

### Docker workflow
- Use Docker/Docker Compose to run and test the project consistently.
- `./build.sh` runs the build inside the container. Update `REPO_NAME.txt` to your GitHub Pages repo name so generated links are rewritten correctly for deployment.
- Run the project in detached mode:
	- `docker compose up -d`
- Open a shell inside the container:
	- `docker compose exec -it statyc bash`

### Docker dependency note
If dependencies change, `docker compose up --build` **reuses** the existing anonymous volume from the previous run. Two options:

1. If the volume is just packages like `.venv` (since `/app/.venv` is writeable), you do not need to rebuild the image. Update deps inside the running container:

```
docker compose exec statyc uv sync
```

2. Force a fresh anonymous volume:

```
docker compose up --build -V
```

### Notes
- Content lives in `content/` and is rendered into `docs/`.
- Styling is in `static/` and copied into the output.
