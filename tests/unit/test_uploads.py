import pymupdf
import pytest

from rag_system.services.uploads import save_pdf_upload


def pdf(text):
    with pymupdf.open() as document:
        document.new_page().insert_text((50, 50), text)
        return document.tobytes()


def test_upload_duplicates_collision_and_path_safety(tmp_path):
    first = pdf("Revenue 100")
    path = save_pdf_upload(tmp_path, "../../report.pdf", first)
    assert path.parent == tmp_path
    assert save_pdf_upload(tmp_path, "report.pdf", first) == path
    other = save_pdf_upload(tmp_path, "report.pdf", pdf("Revenue 200"))
    assert other != path
    assert path.read_bytes() == first


def test_invalid_upload_does_not_save(tmp_path):
    with pytest.raises(Exception):
        save_pdf_upload(tmp_path, "report.pdf", b"not a pdf")
    assert not list(tmp_path.iterdir())


@pytest.mark.parametrize("name", ["D:report.pdf", "report.pdf:stream.pdf", "report.txt"])
def test_reject_invalid_filename(tmp_path, name):
    with pytest.raises(ValueError, match="Choose a PDF"):
        save_pdf_upload(tmp_path, name, pdf("Revenue 100"))
    assert not list(tmp_path.iterdir())
