from packaging.version import Version


def test_versions_order():
    assert Version("1.2.0") > Version("1.10.0")  # wrong on purpose
