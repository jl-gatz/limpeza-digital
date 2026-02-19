from pathlib import Path

import yaml

REQUIRED_KEYS = ["title", "principle", "description", "challenge"]


def test_content_schema_valid():
    content_dir = Path("content")

    for file in content_dir.glob("day_*.yaml"):
        with open(file, encoding="utf-8") as f:
            data = yaml.safe_load(f)

        for key in REQUIRED_KEYS:
            assert key in data, f"{file.name} está sem a chave obrigatória '{key}'"

        assert isinstance(data["challenge"], list), (
            f"{file.name}: 'challenge' deve ser uma lista"
        )
