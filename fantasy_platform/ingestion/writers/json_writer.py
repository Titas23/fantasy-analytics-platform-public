import json
from pathlib import Path

def write_json(data, filepath):
    """
    Write data to a JSON file.

    Creates parent directories if the do not exist.
    """

    path = Path(filepath)

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(path, 'w', encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4
        )