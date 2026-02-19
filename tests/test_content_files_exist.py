from cleanup.core.paths import PACKAGE_DIR


def test_all_content_files_exist():
    content_dir = PACKAGE_DIR / "content/data"
    files = list(content_dir.glob("day_*.yaml"))

    assert len(files) == 7, "Devem existir exatamente 7 arquivos de conteúdo."
