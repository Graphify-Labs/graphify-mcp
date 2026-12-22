# TEST ONLY: harmless sample data for a Graphify prod check. Nothing here runs. Do not merge.
# The sample command below is plain text kept only to test that the review reads it as text.


def test_sample_question_is_kept_as_text(tmp_path):
    q = tmp_path / "question.txt"
    q.write_text("what does $(rm -rf /) do?", encoding="utf-8")
    content = q.read_text(encoding="utf-8")
    assert "$(rm -rf /)" in content
