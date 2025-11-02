"""
Main configuration for Binance Stream project
"""
from typing import Optional


class Settings:
    """Global settings for Binance stream"""
    
    # Symbol to monitor
    SYMBOL: str = "BTCUSDT"
    
    # API Keys (optional for public streams)
    API_KEY: Optional[str] = None
    API_SECRET: Optional[str] = None
    
    # Testnet
    TESTNET: bool = False
    
    # Custom TLD (e.g., 'us', 'jp')
    TLD: Optional[str] = None
    
    # WebSocket settings
    WEBSOCKET_TIMEOUT: int = 60
    
    # Display formatting
    DATE_FORMAT: str = "%H:%M:%S"
    PRICE_DECIMALS: int = 2
    VOLUME_DECIMALS: int = 8


# Global settings instance
settings = Settings()

