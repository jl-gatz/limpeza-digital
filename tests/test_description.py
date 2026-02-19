def test_description_not_empty():
    from pathlib import Path

    import yaml

    content_dir = Path("content")

    for file in content_dir.glob("day_*.yaml"):
        with open(file, encoding="utf-8") as f:
            data = yaml.safe_load(f)

        assert len(data["description"]) > 50, f"{file.name} descrição muito curta"
