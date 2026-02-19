from pathlib import Path

# Arquivo atual → cleanup/core/paths.py
CURRENT_FILE = Path(__file__).resolve()

# cleanup/
PACKAGE_DIR = CURRENT_FILE.parents[1]

# Diretório raiz do projeto (onde está o pyproject.toml)
BASE_DIR = CURRENT_FILE.parents[2]

# Diretórios úteis
CORE_DIR = PACKAGE_DIR / "core"
TESTS_DIR = BASE_DIR / "tests"
MIGRATIONS_DIR = BASE_DIR / "migrations"
ASSETS_DIR = PACKAGE_DIR / "assets"
CONTENT_ROOT = PACKAGE_DIR / "content"
CONTENT_DATA_DIR = CONTENT_ROOT / "data"


# Arquivos comuns
PYPROJECT_FILE = BASE_DIR / "pyproject.toml"
ENV_FILE = BASE_DIR / ".env"
SQLITE_DB_FILE = BASE_DIR / "app.db"
