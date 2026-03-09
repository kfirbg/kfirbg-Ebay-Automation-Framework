class SearchPageLocators:
    search_box_locators = {
        "ID": "#gh-ac",
        "ARIA_LABEL": "input[aria-label='Search for anything']",
        "NAME": "input[name='_nkw']"
    }
    
    search_btn_locators = {
        "ID": "#gh-search-btn",
        "VALUE": "button[value='Search']",
        "PLAYWRIGHT_TEXT": "button:has-text('Search')"
    }
    
    sort_btn_locators = {
        "ARIA_LABEL": "button[aria-label='Sort']", 
        "PLAYWRIGHT_TEXT": "button:has-text('Sort:')",
        "CLASS": "button.fake-menu-button__button" 
    }

    price_min_input_locators = {
        "ARIA_LABEL": "input[aria-label*='Minimum Value']", 
        "CSS_CLASS": ".x-textrange__input--from input",
        "XPATH": "//input[contains(@aria-label, 'Minimum')]"
    }
    
    price_max_input_locators = {
        "ARIA_LABEL": "input[aria-label*='Maximum Value']",
        "CSS_CLASS": ".x-textrange__input--to input",
        "XPATH": "//input[contains(@aria-label, 'Maximum')]"
    }
    
    price_submit_btn_locators = {
        "ARIA_LABEL": "button[aria-label='Submit price range']",
        "TITLE": "button[title='Submit price range']",
        "XPATH": "//button[@aria-label='Submit price range']"
    }

    price_option_under_locators = {
        "ARIA_LABEL": "input[aria-label^='Under']",
        "HREF_PARAM": "a[href*='_udhi=']:not([href*='_udlo='])",
        "CSS_INDEX": "ul.x-refine__price__selection-group li:nth-child(1)"
    }
    
    price_option_between_locators = {
        "ARIA_LABEL": "input[aria-label*=' to ']",
        "HREF_PARAM": "a[href*='_udlo='][href*='_udhi=']",
        "CSS_INDEX": "ul.x-refine__price__selection-group li:nth-child(2)"
    }
    
    price_option_over_locators = {
        "ARIA_LABEL": "input[aria-label^='Over']",
        "HREF_PARAM": "a[href*='_udlo=']:not([href*='_udhi='])",
        "CSS_INDEX": "ul.x-refine__price__selection-group li:nth-child(3)"
    }

    active_price_filter_locators = {
    "CSS": "ul.srp-carousel-list a[href*='_udlo'][href*='_udhi']",
    "PLAYWRIGHT_TEXT": "a.srp-carousel-list__item-link--truncated:has-text('Remove filter')",
    "XPATH": "//ul[contains(@class, 'srp-carousel-list')]//a[contains(@href, '_udlo')]"
    }

    active_min_price_filter_locators = {
        "CSS": "li.srp-multi-aspect__item--applied a",
        "PLAYWRIGHT_TEXT": "a.srp-carousel-list__item-link--truncated-small-item:has-text('Over')",
        "HREF": "a[href*='_udlo'][class*='truncated-small-item']"
    }