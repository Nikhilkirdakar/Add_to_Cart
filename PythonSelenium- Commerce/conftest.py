import pytest
from selenium import webdriver
from Test.test_demo import options


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name",
        action="store",
        default="chrome",
        help="Browser name"
    )


@pytest.fixture(scope="function")
def browserInstance(request):

    browser_name = request.config.getoption(
        "browser_name"
    )

    if browser_name.lower() == "chrome":
        driver = webdriver.Chrome(
            options=options
        )

    elif browser_name.lower() == "firefox":
        driver = webdriver.Firefox()

    else:
        raise ValueError(
            f"Unsupported browser: {browser_name}"
        )

    driver.implicitly_wait(5)
    driver.maximize_window()

    yield driver

    driver.quit()