"""
Handlers for processing Binance WebSocket messages
"""
from typing import Dict, Any
from datetime import datetime
from src.utils.colors import Colors, format_price, format_volume, format_symbol, format_time, format_trade_direction
from src.config.settings import settings


class TradeHandler:
    """Handler for trade stream messages"""
    
    def __init__(self):
        self.trade_count = 0
    
    def process(self, msg: Dict[str, Any]) -> None:
        """
        Process a trade message
        
        Args:
            msg: Message from WebSocket
        """
        # Error handling
        if msg.get('e') == 'error':
            print(f"{Colors.RED}[ERROR]{Colors.RESET} {msg.get('m', 'Unknown error')}")
            return
        
        # Extract data from message
        try:
            symbol = msg.get('s', '')
            price = float(msg.get('p', 0))
            quantity = float(msg.get('q', 0))
            trade_time = msg.get('T', 0)
            is_buyer_maker = msg.get('m', False)  # True if sell, False if buy
            
            self.trade_count += 1
            
            # Format and print
            self._display_trade(symbol, price, quantity, trade_time, is_buyer_maker)
            
        except (ValueError, KeyError) as e:
            print(f"{Colors.RED}[ERROR]{Colors.RESET} Error parsing message: {e}")
    
    def _display_trade(self, symbol: str, price: float, quantity: float, 
                      trade_time: int, is_buyer_maker: bool) -> None:
        """
        Display a trade in the terminal
        
        Args:
            symbol: Trade symbol
            price: Trade price
            quantity: Traded quantity
            trade_time: Trade timestamp
            is_buyer_maker: True if sell, False if buy
        """
        color, direction = format_trade_direction(is_buyer_maker)
        time_str = format_time(trade_time)
        
        # Format values
        price_str = format_price(price, color)
        volume_str = format_volume(quantity)
        symbol_str = format_symbol(symbol)
        
        # Create formatted line
        trade_type = f"{color}{Colors.BOLD}{'SELL' if is_buyer_maker else 'BUY'}{Colors.RESET}"
        
        line = (
            f"{time_str} │ "
            f"{trade_type} │ "
            f"{symbol_str} │ "
            f"Price: {price_str} │ "
            f"Volume: {volume_str}"
        )
        
        print(line)


class TickerHandler:
    """Handler for ticker stream messages"""
    
    def __init__(self):
        self.last_price = None
        self.update_count = 0
    
    def process(self, msg: Dict[str, Any]) -> None:
        """
        Process a ticker message
        
        Args:
            msg: Message from WebSocket
        """
        # Error handling
        if msg.get('e') == 'error':
            print(f"{Colors.RED}[ERROR]{Colors.RESET} {msg.get('m', 'Unknown error')}")
            return
        
        # Handle multiplex socket (contains 'stream' and 'data')
        if 'data' in msg:
            msg = msg['data']
        
        try:
            symbol = msg.get('s', '')
            current_price = float(msg.get('c', 0))  # Current price
            price_change = float(msg.get('P', 0))  # Percentage change
            high_24h = float(msg.get('h', 0))  # 24h high
            low_24h = float(msg.get('l', 0))  # 24h low
            volume_24h = float(msg.get('v', 0))  # 24h volume
            
            self.update_count += 1
            
            # Determine color based on change
            price_color = Colors.GREEN if price_change >= 0 else Colors.RED
            change_symbol = "+" if price_change >= 0 else ""
            
            self._display_ticker(
                symbol, current_price, price_change, change_symbol,
                high_24h, low_24h, volume_24h, price_color
            )
            
            self.last_price = current_price
            
        except (ValueError, KeyError) as e:
            print(f"{Colors.RED}[ERROR]{Colors.RESET} Error parsing message: {e}")
    
    def _display_ticker(self, symbol: str, current_price: float, price_change: float,
                       change_symbol: str, high_24h: float, low_24h: float,
                       volume_24h: float, price_color: str) -> None:
        """
        Display a ticker in the terminal
        
        Args:
            symbol: Symbol
            current_price: Current price
            price_change: Percentage change
            change_symbol: Symbol for change (+ or -)
            high_24h: 24h high
            low_24h: 24h low
            volume_24h: 24h volume
            price_color: Color for price
        """
        time_str = format_time()
        symbol_str = format_symbol(symbol)
        price_str = format_price(current_price, price_color)
        change_str = f"{price_color}{change_symbol}{price_change:.2f}%{Colors.RESET}"
        
        # Format values
        high_str = format_price(high_24h)
        low_str = format_price(low_24h)
        volume_str = format_volume(volume_24h)
        
        # Create formatted line
        line = (
            f"{time_str} │ "
            f"{symbol_str} │ "
            f"Price: {price_str} ({change_str}) │ "
            f"24h High: {high_str} │ "
            f"24h Low: {low_str} │ "
            f"24h Volume: {volume_str}"
        )
        
        print(line)

