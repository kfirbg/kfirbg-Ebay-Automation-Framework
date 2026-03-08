from utils.logger import get_logger
from playwright.sync_api import Page, TimeoutError, Locator
from utils.config_manager import ConfigManager

logger = get_logger(__name__)

class BasePage:
    def __init__(self, page: Page, url: str = "") -> None:
        """
        Initialize the BasePage with the given page.
        
        Args:
            page (Page): The page to use for the base page.
            url (str): The URL of the page.
        """
        self.page = page
        self.url = url

    def open_page(self) -> None:
        """
        Opens the page.
        
        Returns:
            None
        """
        logger.info(f"Opening page: {self.url}")
        self.page.goto(self.url)

    def find_element(self, locators: dict[str, str], timeout: int = ConfigManager.DEFAULT_TIMEOUT) -> Locator:
        """
        Finds an element using a dictionary of locators.
        
        Args:
            locators (dict[str, str]): A dictionary mapping locator strategies (keys) to locator strings (values).
            timeout (int): The timeout in milliseconds to wait for the element.
        
        Returns:
            Locator: The found element.
        
        Raises:
            Exception: If the element is not found using any of the provided locators.
        """
        for strategy, loc in locators.items():
            logger.info(f"Attempting to find element using '{strategy}' locator: {loc}")
            try:
                locator_obj = self.page.locator(loc)
                locator_obj.wait_for(state="visible", timeout=timeout)
                logger.info(f"Successfully found element with '{strategy}' locator: {loc}")
                return locator_obj
            except TimeoutError:
                logger.warning(f"TimeoutError: Failed to find element with '{strategy}' locator {loc} within {timeout}ms")
                continue
        
        logger.critical("Element not found using any of the provided locators")
        raise Exception("Element not found using any of the provided locators")
