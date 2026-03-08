class ConfigManager:
    """
    Centralized configuration manager for the automation framework.
    Later, this can be upgraded to read from a .env file or JSON config.
    """
    BASE_URL = "https://www.ebay.com"
    
    DEFAULT_TIMEOUT = 3000