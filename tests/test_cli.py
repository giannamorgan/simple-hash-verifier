from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_d02641():
    raw = [" alpha ", "cobalt\n", "  ", "cache"]
    assert process_data(raw) == ["alpha", "cobalt", "cache"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
