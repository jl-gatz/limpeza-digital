from typing import Any, Dict

import yaml

from cleanup.core.paths import CONTENT_DATA_DIR


class ContentNotFound(Exception):
    pass


def load_content(day: int) -> Dict[str, Any]:
    file_path = CONTENT_DATA_DIR / f"day_{day + 1}.yaml"

    if not file_path.exists():
        raise ContentNotFound(f"Arquivo não encontrado: {file_path}")

    with open(file_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    required_keys = ["title", "principle", "description", "challenge"]
    for key in required_keys:
        if key not in data:
            raise ValueError(f"Conteúdo inválido: chave ausente '{key}'")

    return data
