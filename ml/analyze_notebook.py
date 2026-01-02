import json

try:
    with open("ml/IPO_predicter_model_file.ipynb", "r") as f:
        nb = json.load(f)

    print("Notebook loaded.")
    for cell in nb['cells']:
        if cell['cell_type'] == 'code':
            source = "".join(cell['source'])
            if ".save" in source or "booster" in source or "lgb.Booster" in source:
                print("--- Code Snippet ---")
                print(source)
                print("...")

except Exception as e:
    print(f"Error: {e}")
