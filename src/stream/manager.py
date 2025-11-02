"""
Manager for handling Binance WebSocket connections
"""
import threading
from binance import ThreadedWebsocketManager
from typing import Optional, Callable, Dict, Any
from src.config.settings import settings
from src.stream.handlers import TradeHandler, TickerHandler


class BinanceStreamManager:
    """
    Manager for handling Binance WebSocket streams in a scalable way
    """
    
    def __init__(self, symbol: Optional[str] = None):
        """
        Initialize the manager
        
        Args:
            symbol: Symbol to monitor (default: from settings)
        """
        self.symbol = symbol or settings.SYMBOL
        self.ws_manager: Optional[ThreadedWebsocketManager] = None
        self.trade_handler = TradeHandler()
        self.ticker_handler = TickerHandler()
        self.active_streams: Dict[str, str] = {}  # stream_name -> stream_name
        self._stop_event = threading.Event()  # Event to handle interruption
    
    def start(self) -> None:
        """Start the WebSocket manager"""
        if self.ws_manager is None:
            self.ws_manager = ThreadedWebsocketManager(
                api_key=settings.API_KEY,
                api_secret=settings.API_SECRET,
                testnet=settings.TESTNET
            )
            self.ws_manager.start()
    
    def stop(self) -> None:
        """Stop all streams and close the manager"""
        self._stop_event.set()  # Signal interruption
        if self.ws_manager:
            self.ws_manager.stop()
            self.ws_manager = None
            self.active_streams.clear()
    
    def is_stopped(self) -> bool:
        """Check if stream has been stopped"""
        return self._stop_event.is_set()
    
    def start_trade_stream(self) -> Optional[str]:
        """
        Start trade stream
        
        Returns:
            Name of started stream or None if error
        """
        if not self.ws_manager:
            self.start()
        
        try:
            stream_name = self.ws_manager.start_trade_socket(
                callback=self._trade_callback,
                symbol=self.symbol
            )
            self.active_streams['trade'] = stream_name
            return stream_name
        except Exception as e:
            print(f"[ERROR] Error starting trade stream: {e}")
            return None
    
    def start_ticker_stream(self) -> Optional[str]:
        """
        Start ticker stream
        
        Returns:
            Name of started stream or None if error
        """
        if not self.ws_manager:
            self.start()
        
        try:
            # Use multiplex socket for symbol-specific ticker
            # Stream format: btcusdt@ticker
            stream_name_lower = self.symbol.lower()
            stream_path = f"{stream_name_lower}@ticker"
            
            stream_name = self.ws_manager.start_multiplex_socket(
                callback=self._ticker_callback,
                streams=[stream_path]
            )
            self.active_streams['ticker'] = stream_name
            return stream_name
        except Exception as e:
            print(f"[ERROR] Error starting ticker stream: {e}")
            return None
    
    def stop_stream(self, stream_type: str) -> bool:
        """
        Stop a specific stream
        
        Args:
            stream_type: Stream type ('trade' or 'ticker')
        
        Returns:
            True if stream was stopped, False otherwise
        """
        if stream_type not in self.active_streams:
            return False
        
        if self.ws_manager:
            stream_name = self.active_streams[stream_type]
            self.ws_manager.stop_socket(stream_name)
            del self.active_streams[stream_type]
            return True
        
        return False
    
    def _trade_callback(self, msg: Dict[str, Any]) -> None:
        """Callback for trade messages"""
        self.trade_handler.process(msg)
    
    def _ticker_callback(self, msg: Dict[str, Any]) -> None:
        """Callback for ticker messages"""
        self.ticker_handler.process(msg)
    
    def join(self) -> None:
        """
        Join the manager thread to main thread
        Stops when stop() is called or when _stop_event is set
        """
        if self.ws_manager:
            # Use a loop that periodically checks if it should stop
            # instead of join() which blocks indefinitely
            try:
                while not self._stop_event.is_set():
                    # Check every 0.5 seconds
                    if self._stop_event.wait(timeout=0.5):
                        break
            except KeyboardInterrupt:
                self.stop()
            except Exception:
                self.stop()

