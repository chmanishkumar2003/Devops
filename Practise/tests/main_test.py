import sys
sys.path.insert(0,"app")

from main import home , health_check

def test_home():
    assert home() == " Welcome to ci/cd"
    " project "

def test_health_check():
    result = health_check()
    assert result["status"] == "healthy"
    assert result["version"] == "1.0"

if __name__ == "__main__":
    test_home()
    test_health_check()
    print("All tests are passed")
