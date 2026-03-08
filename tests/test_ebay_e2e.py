from pages.home_page.home_page import HomePage

def test_home_page_title(home_page: HomePage):
    
    print("\n--- Starting Home Page Test ---")
    home_page.print_home_page_title()
    print("--- Test Passed Successfully ---")