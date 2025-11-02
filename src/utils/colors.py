"""
Module for terminal color management
Uses colorama for cross-platform compatibility
"""
from colorama import Fore, Style, init
from typing import Optional, Tuple

# Initialize colorama for Windows
init(autoreset=True)


class Colors:
    """Class to manage terminal colors"""
    
    # Base colors
    RESET = Style.RESET_ALL
    BOLD = Style.BRIGHT
    DIM = Style.DIM
    
    # Main colors
    GREEN = Fore.GREEN
    RED = Fore.RED
    YELLOW = Fore.YELLOW
    BLUE = Fore.BLUE
    CYAN = Fore.CYAN
    MAGENTA = Fore.MAGENTA
    WHITE = Fore.WHITE
    
    # Colors for trades
    BUY_COLOR = GREEN
    SELL_COLOR = RED
    
    # Colors for information
    PRICE_COLOR = CYAN
    VOLUME_COLOR = YELLOW
    SYMBOL_COLOR = MAGENTA
    TIME_COLOR = DIM + WHITE


def format_price(price: float, color: Optional[str] = None) -> str:
    """
    Format price with color
    
    Args:
        price: Price to format
        color: Optional color (default: Colors.PRICE_COLOR)
    
    Returns:
        Formatted string with color
    """
    if color is None:
        color = Colors.PRICE_COLOR
    
    price_str = f"{price:,.2f}"
    return f"{color}{price_str}{Colors.RESET}"


def format_volume(volume: float, color: Optional[str] = None) -> str:
    """
    Format volume with color
    
    Args:
        volume: Volume to format
        color: Optional color (default: Colors.VOLUME_COLOR)
    
    Returns:
        Formatted string with color
    """
    if color is None:
        color = Colors.VOLUME_COLOR
    
    volume_str = f"{volume:,.8f}"
    return f"{color}{volume_str}{Colors.RESET}"


def format_symbol(symbol: str) -> str:
    """
    Format symbol with color
    
    Args:
        symbol: Symbol to format
    
    Returns:
        Formatted string with color
    """
    return f"{Colors.SYMBOL_COLOR}{Colors.BOLD}{symbol}{Colors.RESET}"


def format_time(timestamp: Optional[int] = None) -> str:
    """
    Format timestamp with color
    
    Args:
        timestamp: Unix timestamp (optional, uses datetime.now() if None)
    
    Returns:
        Formatted string with color
    """
    from datetime import datetime
    if timestamp:
        dt = datetime.fromtimestamp(timestamp / 1000)
    else:
        dt = datetime.now()
    
    time_str = dt.strftime("%H:%M:%S")
    return f"{Colors.TIME_COLOR}{time_str}{Colors.RESET}"


def format_trade_direction(is_buyer_maker: bool) -> Tuple[str, str]:
    """
    Returns color and symbol for trade direction
    
    Args:
        is_buyer_maker: True if it's a sell, False if it's a buy
    
    Returns:
        Tuple (color, symbol)
    """
    if is_buyer_maker:
        return Colors.SELL_COLOR, "↓"
    else:
        return Colors.BUY_COLOR, "↑"

