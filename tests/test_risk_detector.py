
from core.risk_detector import detect_risks


def test_delete_operation_is_high_risk():
    operation = {
        "method": "DELETE",
        "path": "/users/{id}",
        "operationId": "deleteUser"
    }

    result = detect_risks(operation)

    assert "destructive" in result["risk_flags"]
    assert result["requires_confirmation"] is True


def test_payment_operation_is_financial():
    operation = {
        "method": "POST",
        "path": "/payments",
        "operationId": "createPayment"
    }

    result = detect_risks(operation)

    assert "financial" in result["risk_flags"]
    assert result["requires_confirmation"] is True


def test_normal_weather_operation_is_low_risk():
    operation = {
        "method": "GET",
        "path": "/weather",
        "operationId": "getWeather"
    }

    result = detect_risks(operation)

    assert result["risk_flags"] == []
    assert result["requires_confirmation"] is False
