"""Execute the reviewed notebook from the root, without persisting private outputs."""
from pathlib import Path
import nbformat
from nbclient import NotebookClient

book = nbformat.read("notebooks/rwe.ipynb", as_version=4)
NotebookClient(book, timeout=90, kernel_name="python3").execute()
for cell in book.cells:
    if cell.cell_type == "code":
        print(cell.execution_count, [out.get("text", out.get("data")) for out in cell.outputs])
Path("output").mkdir(exist_ok=True)
nbformat.write(book, "output/executed.ipynb")
