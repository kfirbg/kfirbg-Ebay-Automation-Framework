import pytest
from playwright.sync_api import Page
from utils.logger import get_logger
from pages.home_page.home_page import HomePage

logger = get_logger(__name__)

@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """
    Append the start-maximized argument safely without overwriting existing args.
    """
    current_args = browser_type_launch_args.get("args", [])
    
    return {
        **browser_type_launch_args,
        "args": current_args + ["--start-maximized"]
    }

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """
    Disable Playwright's default viewport constraint to allow full-screen rendering.
    """
    return {
        **browser_context_args,
        "no_viewport": True
    }

@pytest.fixture
def home_page(page: Page) -> HomePage:
    """
    Initializes the HomePage and navigates to its default URL.
    """
    logger.info("Initializing HomePage fixture and loading the site...")
    
    home_page_obj = HomePage(page)
    home_page_obj.open_page()
    
    return home_page_obj