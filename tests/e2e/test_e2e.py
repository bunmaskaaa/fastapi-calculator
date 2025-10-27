import subprocess
import time
import os
import signal
import requests
import pytest

from playwright.sync_api import Page, expect

SERVER_URL = "http://127.0.0.1:8000"

@pytest.fixture(scope="session", autouse=True)
def server():
    proc = subprocess.Popen(
        ["uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", "8000"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        preexec_fn=os.setsid  # so we can kill the whole group
    )

    # wait until healthy
    for _ in range(50):
        try:
            r = requests.get(f"{SERVER_URL}/health", timeout=0.5)
            if r.status_code == 200:
                break
        except Exception:
            pass
        time.sleep(0.1)

    yield

    # teardown
    try:
        os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
    except Exception:
        pass

@pytest.mark.e2e
def test_add_in_ui(page: Page):
    page.goto(SERVER_URL)
    page.select_option("#op", value="add")
    page.fill("#a", "2")
    page.fill("#b", "3")
    page.click("#go")
    expect(page.locator("#out")).to_have_text("Result: 5")

@pytest.mark.e2e
def test_divide_by_zero_in_ui(page: Page):
    page.goto(SERVER_URL)
    page.select_option("#op", value="divide")
    page.fill("#a", "1")
    page.fill("#b", "0")
    page.click("#go")
    expect(page.locator("#out")).to_contain_text("Error: Cannot divide by zero")