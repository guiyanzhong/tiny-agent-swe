from app.report import report


def test_report():
    assert report([1, 2, 3]) == {"count": 3, "total": 6}
