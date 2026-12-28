
from unittest.mock import patch, Mock
from core.mock_tester import check_api_endpoint

@patch("core.mock_tester.requests.request")
def test_api_endpoint_success(mock_request):

    mock_response = Mock()
    mock_response.ok = True
    mock_response.status_code = 200
    mock_response.text = '{"message": "Success"}'

    mock_request.return_value = mock_response

    result = check_api_endpoint(
        base_url="http://mock-server",
        path="/weather",
        method="GET",
        params={"city": "Pune"}
    )

    assert result["success"] is True
    assert result["status_code"] == 200


@patch("core.mock_tester.requests.request")
def test_api_endpoint_failure(mock_request):

    mock_response = Mock()
    mock_response.ok = False
    mock_response.status_code = 404
    mock_response.text = "Not Found"

    mock_request.return_value = mock_response

    result = check_api_endpoint(
        base_url="http://mock-server",
        path="/unknown",
        method="GET"
    )

    assert result["success"] is False
    assert result["status_code"] == 404


@patch("core.mock_tester.requests.request")
def test_api_endpoint_connection_error(mock_request):

    import requests

    mock_request.side_effect = requests.ConnectionError(
        "Connection failed"
    )

    result = check_api_endpoint(
        base_url="http://mock-server",
        path="/weather"
    )

    assert result["success"] is False
    assert result["status_code"] is None
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread


def test_api_endpoint_with_local_mock_server():

    class MockHandler(BaseHTTPRequestHandler):

        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"message": "Mock server working"}')

        def log_message(self, format, *args):
            pass

    server = ThreadingHTTPServer(
        ("127.0.0.1", 0),
        MockHandler
    )

    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()

    try:
        port = server.server_address[1]

        result = check_api_endpoint(
            base_url=f"http://127.0.0.1:{port}",
            path="/weather",
            method="GET"
        )

        assert result["success"] is True
        assert result["status_code"] == 200
        assert "Mock server working" in result["response"]

    finally:
        server.shutdown()
        server.server_close()
        thread.join()