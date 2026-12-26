"""Guest playback and access refusals are separate from transient CDN failures."""
import httpx
import pytest

from util.download.downloader.parse_worker import ParseAbortError, ParseWorker
from util.download.task.info import TaskInfo

@pytest.mark.parametrize("status", [401, 403, 412, 429])
def test_http_refusal_does_not_repeat_request(monkeypatch, status):
    worker = ParseWorker(TaskInfo())
    count = []
    errors = []
    def fail():
        count.append(status)
        request = httpx.Request("GET", "https://example.invalid/play")
        raise httpx.HTTPStatusError("access refused", request=request, response=httpx.Response(status, request=request))
    monkeypatch.setattr(worker, "get_info", fail)
    monkeypatch.setattr(worker, "on_parse_error", errors.append)
    monkeypatch.setattr(worker, "wait_before_retry", lambda: pytest.fail("access error must not retry"))
    worker.run_with_retry()
    assert count == [status] and len(errors) == 1

@pytest.mark.parametrize("code", [-352, -412, -509])
def test_json_refusal_is_permanent(code):
    worker = ParseWorker(TaskInfo())
    with pytest.raises(ParseAbortError):
        worker.check_response({"code": code, "message": "access refused"})
