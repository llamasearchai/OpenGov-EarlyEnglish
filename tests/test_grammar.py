from opengov_english.core.grammar import Grammar


def test_sva_checks() -> None:
    g = Grammar()
    issues = g.check_sva("He go to school. They goes home.")
    assert any("He go" in m for m in issues)
    assert any("They goes" in m for m in issues)


def test_aspect_flags() -> None:
    g = Grammar()
    flags = g.aspect_flags("She is running and has finished already.")
    assert flags["progressive"] is True
    assert flags["perfect"] is True
