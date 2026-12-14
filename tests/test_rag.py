from helpdesk.rag import search


def test_search_finds_right_doc():
    assert search("how do I reset my password", k=1)[0][0] == "password-reset.md"
    assert search("hotel limit in metro city", k=1)[0][0] == "reimbursement.md"
    assert search("how many days can I work from home", k=1)[0][0] == "wfh-policy.md"
