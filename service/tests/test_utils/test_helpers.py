from app.utils.helpers import remove_none_values


def test_remove_none_values():
    data = {"a": 1, "b": None, "c": "test", "d": None}
    result = remove_none_values(data)
    assert result == {"a": 1, "c": "test"}
    assert "b" not in result
    assert "d" not in result


def test_remove_none_values_empty():
    data = {}
    result = remove_none_values(data)
    assert result == {}


def test_remove_none_values_no_none():
    data = {"a": 1, "b": "test", "c": 3.14}
    result = remove_none_values(data)
    assert result == data