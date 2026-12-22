import pytest
from rest_framework.exceptions import ValidationError
from BusinessLogic.services import QueryServices, ExplainServices

def test_query_and_explain_lengths():
    q = QueryServices()
    e = ExplainServices()

    with pytest.raises(ValidationError):
        q.validate_title("قصير")

    with pytest.raises(ValidationError):
        q.validate_bug_text("خلل")

    with pytest.raises(ValidationError):
        e.validate_explain("شرح")




