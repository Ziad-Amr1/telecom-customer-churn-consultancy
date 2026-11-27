import nbformat as nbf
import json

NB_PATH = r"E:\course\03_Programming_Data\data_engineering\projects\Final_GUI\notebooks\final_submission.ipynb"

with open(NB_PATH, "r", encoding="utf-8") as f:
    nb = nbf.read(f, as_version=4)

# All 51 original cell IDs (from prior analysis of the notebook)
original_ids = [
    "ccac1b2d", "e07c70e4", "ffbe4f26", "c1e68300", "51020eee",
    "5904a128", "d8c1af08", "8dade9a0", "8a73f6f5", "8fa815df",
    "db1eec9a", "b6bcf2ae", "f47a84e3", "fb2a09d9", "ffbf380d",
    "fa74777c", "36bfe8a1", "5769a7cf", "b38f99ad", "5e941bad",
    "59f77f5b", "6a8e68cc", "4f71dc9b", "95f6c366", "1f7d98b8",
    "e8e63eb6", "92a68f53", "71cef8fc", "35f0b886", "155dcd79",
    "ad9d638b", "2fc91f47", "812c6ed7", "bdf39eb1", "09d1fe88",
    "48d10c99", "12b7e9dd", "808f148c", "3a364d09", "7ad594f6",
    "c330d046", "bc47302d", "a92cb80c", "0928ab1d", "5fb4d6d1",
    "5c997fd8", "e87bef93", "b455b66b", "fa3267b4", "11813a35",
    "d81b9366"
]

# IDs to remove
remove_ids = {
    "92a68f53",   # duplicate value_counts
    "35f0b886",   # empty
    "812c6ed7",   # redundant boxplot eqpdays
    "bdf39eb1",   # redundant boxplot ovrrev_Mean
    "09d1fe88",   # redundant boxplot change_mou
    "d81b9366",   # trailing empty
    "b6bcf2ae",   # old "Initial Hypothesis" markdown (replaced by new version)
}

keep_ids = set(original_ids) - remove_ids
print(f"Original cells: {len(original_ids)}")
print(f"Keeping: {len(keep_ids)}")

# Extract original cells in order from the current notebook
original_cells = []
for c in nb.cells:
    cid = c.get("id")
    if cid in keep_ids:
        original_cells.append(c)

print(f"Found {len(original_cells)} original cells")

# Build a new notebook with just the original cells preserving metadata
nb_new = nbf.v4.new_notebook()
nb_new.metadata = nb.metadata
nb_new.cells = original_cells

# Save as base version
BASE_PATH = NB_PATH.replace("final_submission.ipynb", "final_submission_base.ipynb")
with open(BASE_PATH, "w", encoding="utf-8") as f:
    nbf.write(nb_new, f)

# Also overwrite the main notebook
with open(NB_PATH, "w", encoding="utf-8") as f:
    nbf.write(nb_new, f)

print(f"\nSaved base notebook with {len(original_cells)} cells")
print(f"Cell types: {sum(1 for c in original_cells if c.cell_type == 'code')} code, {sum(1 for c in original_cells if c.cell_type == 'markdown')} markdown")

# Show structure
for i, c in enumerate(original_cells):
    src = "".join(c.source)[:90].replace("\n", " | ")
    print(f"  {i:2d} [{c.cell_type:4}] id={c.get('id','?'):12s} | {src}")
