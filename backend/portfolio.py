from pathlib import Path

from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from app import app

assets = Path(__file__).parent / "dist"
app.mount("/assets", StaticFiles(directory=assets / "assets"), name="assets")


@app.get("/{path:path}", include_in_schema=False)
def frontend(path: str):
    if path in {"gmu-logo.png", "bg.jpg"}:
        return FileResponse(assets / path)
    return FileResponse(assets / "index.html")
