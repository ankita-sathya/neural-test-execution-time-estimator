import json

def predict_execution_time(script_complexity: float, historical_telemetry: float) -> float:
    """Predicts execution duration based on script complexity and historical telemetry."""
    return script_complexity * historical_telemetry * 0.1

def calculate_average_complexity(test_cases: list) -> float:
    """Calculates the average complexity of a list of test cases."""
    return sum(test_case['complexity'] for test_case in test_cases) / len(test_cases)

def calculate_average_telemetry(test_cases: list) -> float:
    """Calculates the average historical telemetry of a list of test cases."""
    return sum(test_case['telemetry'] for test_case in test_cases) / len(test_cases)

def demo() -> dict:
    """Runs the prediction functions on small built-in realistic sample data."""
    test_cases = [
        {'complexity': 2, 'telemetry': 1.5},
        {'complexity': 3, 'telemetry': 2.0},
        {'complexity': 2.5, 'telemetry': 1.8},
        {'complexity': 3.5, 'telemetry': 2.2}
    ]
    avg_complexity = calculate_average_complexity(test_cases)
    avg_telemetry = calculate_average_telemetry(test_cases)
    predicted_time = predict_execution_time(avg_complexity, avg_telemetry)
    return {'average_complexity': avg_complexity, 'average_telemetry': avg_telemetry, 'predicted_time': predicted_time}

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
