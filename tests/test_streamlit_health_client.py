from unittest.mock import MagicMock, patch

from streamlit_app.health_client import fetch_health


@patch("streamlit_app.health_client.urlopen")
def test_fetch_health_ok(mock_urlopen: MagicMock) -> None:
    mock_resp = MagicMock()
    mock_resp.read.return_value = b'{"status": "ok"}'
    mock_cm = MagicMock()
    mock_cm.__enter__.return_value = mock_resp
    mock_cm.__exit__.return_value = None
    mock_urlopen.return_value = mock_cm

    assert fetch_health("http://localhost:8000") == {"status": "ok"}


@patch("streamlit_app.health_client.urlopen", side_effect=OSError)
def test_fetch_health_unreachable(_mock: MagicMock) -> None:
    assert fetch_health("http://localhost:8000") is None
