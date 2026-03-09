from playwright.sync_api import Page
from pages.base_page.base_page import BasePage
from utils.config_manager import ConfigManager
from utils.logger import get_logger
from pages.search_page.search_page_locators import SearchPageLocators
from utils.enums import SortOption, ShippingOption

logger = get_logger(__name__)

class SearchPage(BasePage):
    def __init__(self, page: Page):
        """
        Initializes the SearchPage.
        
        Args:
            page (Page): The page to use for the search page.
        """
        super().__init__(page, url=ConfigManager.BASE_URL)
        #Serch
        self.search_box_locators = SearchPageLocators.search_box_locators
        self.search_btn_locators = SearchPageLocators.search_btn_locators
        #Sort
        self.sort_btn_locators = SearchPageLocators.sort_btn_locators
        #Price
        self.price_min_input_locators = SearchPageLocators.price_min_input_locators
        self.price_max_input_locators = SearchPageLocators.price_max_input_locators
        self.price_submit_btn_locators = SearchPageLocators.price_submit_btn_locators
        self.price_option_under_locators = SearchPageLocators.price_option_under_locators
        self.price_option_between_locators = SearchPageLocators.price_option_between_locators
        self.price_option_over_locators = SearchPageLocators.price_option_over_locators
        self.active_price_filter_locators = SearchPageLocators.active_price_filter_locators
        self.active_min_price_filter_locators = SearchPageLocators.active_min_price_filter_locators


    def search_item(self, item_name: str) -> None:
        """
        Global header action: Searches for an item from any page.
        
        Args:
            item_name (str): The name of the item to search for.
        
        Returns:
            None
        """
        logger.info(f"Searching for item: '{item_name}'")
        
        search_input = self.find_element(self.search_box_locators)
        search_input.fill(item_name)
        
        self.find_element(self.search_btn_locators).click()
        self.page.wait_for_load_state("domcontentloaded")
        

    def sort_list_search_results(self, sort_option: SortOption) -> None:
        """
        Sorts the search results based on the given option.
        
        Args:
            sort_option (SortOption): The sort option to use.
            
        Returns:
            None
        """
        logger.info(f"Sorting results by: '{sort_option.name}'")

        sort_btn = self.find_element(self.sort_btn_locators)
        sort_btn.click()
        target_option = self.find_element(sort_option)
        target_option.first.dispatch_event("click")
        self.page.wait_for_load_state("networkidle")
    

    def filter_by_shipping(self, shipping_option: ShippingOption) -> None:
        """
        Filters the search results by a specific shipping option.
        
        Args:
            shipping_option (ShippingOption): The shipping filter to apply.
            
        Returns:
            None
        """
        logger.info(f"Applying shipping filter: '{shipping_option.name}'")
        element = self.find_element(shipping_option)
        
        if element.get_attribute("aria-disabled") == "true":
            logger.warning(f"Cannot click shipping filter '{shipping_option.name}' because it is disabled.")
            raise Exception(f"Shipping filter '{shipping_option.name}' is currently disabled on eBay.")
            
        element.click()
        
        self.page.wait_for_load_state("domcontentloaded")


    def set_custom_price_range(self, min_price: str = "", max_price: str = "") -> None:
        """
        Sets a custom price range using a robust focus-fill-tab sequence.
        Supports Min only, Max only, or both.
        
        Args:
            min_price (str): The minimum price to set.
            max_price (str): The maximum price to set.
            
        Returns:
            None
        """
        logger.info(f"Setting custom price range: Min='{min_price}', Max='{max_price}'")
        fields = []

        if min_price:
            fields.append((self.price_min_input_locators, min_price))
        if max_price:
            fields.append((self.price_max_input_locators, max_price))

        for locator, value in fields:
            element = self.find_element(locator)
            element.click()
            element.fill(value)
            element.press("Tab")
            logger.info(f"Field filled with: {value}")

        submit_btn = self.find_element(self.price_submit_btn_locators)

        if submit_btn.is_enabled():
            submit_btn.click()
            logger.info("Submission completed via button click.")
        elif fields:
            last_locator, _ = fields[-1]
            self.find_element(last_locator).press("Enter")

        self.page.wait_for_load_state("domcontentloaded")
