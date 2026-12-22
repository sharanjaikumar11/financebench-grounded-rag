"""Persist PDF uploads without replacing existing source documents."""

import hashlib
from pathlib import Path


def save_pdf_upload(directory: Path, filename: str, content: bytes) -> Path:
    name = filename.replace("\\", "/").rsplit("/", 1)[-1]
    if not name or ":" in name or Path(name).suffix.lower() != ".pdf":
        raise ValueError("Choose a PDF file")
    if not content or len(content) > 50 * 1024 * 1024:
        raise ValueError("PDF must be between 1 byte and 50 MB")
    import pymupdf

    with pymupdf.open(stream=content, filetype="pdf") as document:
        if document.needs_pass or not document.page_count:
            raise ValueError("PDF must have pages and must not require a password")
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / name
    if target.exists() and target.read_bytes() != content:
        digest = hashlib.sha256(content).hexdigest()[:16]
        target = directory / f"{Path(name).stem}_{digest}.pdf"
    try:
        with target.open("xb") as output:
            output.write(content)
    except FileExistsError:
        if target.read_bytes() != content:
            raise ValueError("A different file already uses this name; rename your PDF") from None
    return target
