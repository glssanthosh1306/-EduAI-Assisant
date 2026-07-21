import json

with open("Landing_Zone_Safety_Project.ipynb", "r", encoding="utf-8") as f:
    nb = json.load(f)

for idx, cell in enumerate(nb.get("cells", [])):
    if cell.get("cell_type") == "code":
        source_text = "".join(cell.get("source", []))
        if any(kw in source_text for kw in ["MinMaxScaler()", "train_test_split", "Pipeline"]):
            print(f"Cell {idx}:")
            print(source_text[:300])
            print("-" * 50)
