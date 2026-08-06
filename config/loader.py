from pathlib import Path

import yaml

class ConfigLoader:
    """Loads YAML configuration files."""

    def __init__(self, config_path: str):
        self.config_path = Path(config_path)

    def load(self) -> dict:
        """Return configuration as a dictionary."""

        with self.config_path.open('r', encoding='utf-8') as file:
            return yaml.safe_load(file)