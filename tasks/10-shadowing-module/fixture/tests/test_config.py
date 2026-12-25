import json

from config import load


def test_load(tmp_path):
    p = tmp_path / "conf.json"
    p.write_text('{"a": 1}', encoding="utf-8")
    assert load(p) == {"a": 1}
    assert json.dumps({"a": 1}) == '{"a": 1}'
