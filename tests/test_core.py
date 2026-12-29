import pytest
from auraflow.core import AuraEngine

def test_engine(tmp_path):
    f = tmp_path / "test.py"
    f.write_text("print('hello')")
    engine = AuraEngine(str(tmp_path))
    res = engine.analyze_workspace()
    assert res["files_count"] == 1
    assert ".py" in res["extensions"]
