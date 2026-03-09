from playwright.sync_api import expect

from pages.search_page.search_page import SearchPage
from utils.enums import SortOption

def test_search_and_sort_by_lowest_price(search_page: SearchPage):
    item_to_search = "Nike Shoes"
    search_page.search_item(item_to_search)
    
    search_page.sort_list_search_results(SortOption.PRICE_SHIPPING_LOWEST)
    sort_btn = search_page.find_element(search_page.sort_btn_locators)
    expected_text = SortOption.PRICE_SHIPPING_LOWEST.value.replace("text='", "").replace("'", "")
    expect(sort_btn).to_contain_text(expected_text)


def test_search_with_custom_price_range(search_page: SearchPage):
    item_to_search = "Laptop"
    min_price, max_price = "1,500.00", "3,500.00"
    expected_text = f"ILS {min_price} to ILS {max_price}"

    search_page.search_item(item_to_search)
    search_page.set_custom_price_range(min_price=min_price, max_price=max_price)
    active_price_filter = search_page.find_element(search_page.active_price_filter_locators)
    expect(active_price_filter).to_contain_text(expected_text)


def test_search_with_minimum_price_only(search_page: SearchPage):
    item_to_search = "Watch"
    min_price = "500.00"
    expected_text = f"Over ILS {min_price}"

    search_page.search_item(item_to_search)
    search_page.set_custom_price_range(min_price=min_price)
    active_price_filter = search_page.find_element(search_page.active_min_price_filter_locators)
    expect(active_price_filter).to_contain_text(expected_text)


def test_search_with_maximum_price_only(search_page: SearchPage):
    item_to_search = "Watch"
    max_price = "500.00"
    expected_text = f"Under ILS {max_price}"

    search_page.search_item(item_to_search)
    search_page.set_custom_price_range(max_price=max_price)
    active_price_filter = search_page.find_element(search_page.active_min_price_filter_locators)
    expect(active_price_filter).to_contain_text(expected_text)