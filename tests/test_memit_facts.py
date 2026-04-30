
def test_facts_module_importable():
    import data.facts as facts  # noqa: F401


def test_facts_list_exists():
    from data.facts import FACTS
    assert isinstance(FACTS, list)


def test_facts_has_at_least_ten_entries():
    from data.facts import FACTS
    assert len(FACTS) >= 10, f"expected >=10 hand-picked facts, got {len(FACTS)}"


def test_each_fact_has_required_keys():
    from data.facts import FACTS
    required = {"prompt", "subject", "target_old", "target_new"}
    for i, f in enumerate(FACTS):
        missing = required - set(f.keys())
        assert not missing, f"fact {i} missing keys: {missing}"


def test_subject_appears_in_prompt():
    from data.facts import FACTS
    for i, f in enumerate(FACTS):
        assert f["subject"].strip() in f["prompt"], (
            f"fact {i}: subject {f['subject']!r} not in prompt {f['prompt']!r}"
        )


def test_targets_nonempty_and_distinct():
    from data.facts import FACTS
    for i, f in enumerate(FACTS):
        assert f["target_old"].strip(), f"fact {i}: empty target_old"
        assert f["target_new"].strip(), f"fact {i}: empty target_new"
        assert f["target_new"] != f["target_old"], (
            f"fact {i}: target_new == target_old"
        )
