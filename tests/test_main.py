import pytest
from src.main import predict_execution_time, calculate_average_complexity, calculate_average_telemetry, demo

def test_predict_execution_time():
    assert predict_execution_time(2, 1.5) == pytest.approx(0.3)
    assert predict_execution_time(3, 2.0) == pytest.approx(0.6)
    assert predict_execution_time(2.5, 1.8) == pytest.approx(0.45)
    assert predict_execution_time(3.5, 2.2) == pytest.approx(0.77)

def test_calculate_average_complexity():
    test_cases = [{'complexity': 2, 'telemetry': 1.5}, {'complexity': 3, 'telemetry': 2.0}]
    assert calculate_average_complexity(test_cases) == pytest.approx(2.5)

def test_calculate_average_telemetry():
    test_cases = [{'complexity': 2, 'telemetry': 1.5}, {'complexity': 3, 'telemetry': 2.0}]
    assert calculate_average_telemetry(test_cases) == pytest.approx(1.75)

def test_demo():
    result = demo()
    assert result['average_complexity'] == pytest.approx(2.75)
    assert result['average_telemetry'] == pytest.approx(1.875)
    assert result['predicted_time'] == pytest.approx(0.515625)
