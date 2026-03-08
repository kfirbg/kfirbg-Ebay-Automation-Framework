from playwright.sync_api import Page
from pages.base_page.base_page import BasePage
from pages.home_page.home_page_locators import HomePageLocators
from utils.logger import get_logger
from utils.config_manager import ConfigManager

logger = get_logger(__name__)

class HomePage(BasePage):
    def __init__(self, page: Page):
        """
        Initializes the HomePage.
        
        Args:
            page (Page): The Playwright page object.
        """
        super().__init__(page, url=ConfigManager.BASE_URL)
        self.locators = HomePageLocators()

    def print_home_page_title(self):
        """
        Prints the title of the home page.
        """
        logger.info(f"Home page title: {self.page.title()}")
