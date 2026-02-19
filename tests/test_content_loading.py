from cleanup.content.service import load_content


def test_load_each_day():
    for day in range(7):
        content = load_content(day)
        assert "title" in content
        assert isinstance(content["challenge"], list)
