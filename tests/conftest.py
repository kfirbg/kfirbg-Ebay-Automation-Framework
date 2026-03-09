import pytest
from playwright.sync_api import Page
from utils.logger import get_logger
from pages.home_page.home_page import HomePage
from pages.search_page.search_page import SearchPage

logger = get_logger(__name__)

@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args) -> dict[str, str]:
    """
    Append the start-maximized argument safely without overwriting existing args.

    Args:
        browser_type_launch_args (dict): The browser type launch arguments.
    
    Returns:
        dict: The browser type launch arguments with the start-maximized argument added.
    """
    current_args = browser_type_launch_args.get("args", [])
    
    return {
        **browser_type_launch_args,
        "args": current_args + ["--start-maximized"]
    }

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args) -> dict[str, str]:
    """
    Disable Playwright's default viewport constraint to allow full-screen rendering.
    
    Args:
        browser_context_args (dict): The browser context arguments.
    
    Returns:
        dict: The browser context arguments with the no_viewport option set to True.
    """
    return {
        **browser_context_args,
        "no_viewport": True
    }

# Pages fixtures
@pytest.fixture
def home_page(page: Page) -> HomePage:
    """
    Initializes the HomePage and navigates to its default URL.
    
    Args:
        page (Page): The page to use for the home page.
    
    Returns:
        HomePage: The home page.
    """
    home_page_obj = HomePage(page)
    home_page_obj.open_page()
    
    return home_page_obj

@pytest.fixture
def search_page(page: Page) -> SearchPage:
    """
    Initializes the SearchPage.
    
    Args:
        page (Page): The page to use for the search page.
    
    Returns:
        SearchPage: The search page.
    """
    search_page_obj = SearchPage(page)
    search_page_obj.open_page()

    return search_page_obj
