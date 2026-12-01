from app.core.roles import role_at_least


def test_role_ordering() -> None:
    assert role_at_least("admin", "viewer")
    assert role_at_least("annotator", "annotator")
    assert not role_at_least("viewer", "annotator")
    assert not role_at_least("unknown", "viewer")
