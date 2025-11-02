"""
Main entry point for Binance Stream Monitor
"""
import sys
import signal
from src.stream.manager import BinanceStreamManager
from src.config.settings import settings
from src.utils.colors import Colors
from src.ui.menu import Menu


def signal_handler(sig, frame):
    """Handles interrupt signal (Ctrl+C)"""
    print(f"\n{Colors.YELLOW}Interrupt received...{Colors.RESET}")
    # Don't use sys.exit() here, let finally handle cleanup
    raise KeyboardInterrupt


def main():
    """Main function"""
    # Register signal handler for Ctrl+C
    signal.signal(signal.SIGINT, signal_handler)
    
    stream_manager = None
    
    try:
        # Show menu to select symbol
        symbol = Menu.show_symbol_menu()
        
        if symbol is None:
            Menu.print_footer("Operation cancelled. Goodbye!")
            return
        
        # Show menu to select streams
        stream_options = Menu.show_stream_options()
        
        if stream_options[0] is None:
            Menu.print_footer("Operation cancelled. Goodbye!")
            return
        
        enable_trade, enable_ticker = stream_options
        
        # Update symbol in settings
        settings.SYMBOL = symbol
        
        # Create stream manager
        stream_manager = BinanceStreamManager(symbol=symbol)
        
        # Show streaming header
        Menu.show_streaming_header(symbol, enable_trade, enable_ticker)
        
        # Start selected streams
        trade_stream = None
        ticker_stream = None
        
        if enable_trade:
            trade_stream = stream_manager.start_trade_stream()
        
        if enable_ticker:
            ticker_stream = stream_manager.start_ticker_stream()
        
        # Show startup status
        Menu.show_startup_status(trade_stream, ticker_stream)
        
        # Verify at least one stream was started
        if not trade_stream and not ticker_stream:
            print(f"{Colors.RED}[ERROR]{Colors.RESET} No streams were started successfully!")
            return
        
        # Keep program running
        stream_manager.join()
        
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Keyboard interrupt...{Colors.RESET}")
    except Exception as e:
        print(f"\n{Colors.RED}[ERROR]{Colors.RESET} Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Cleanup
        if stream_manager:
            stream_manager.stop()
        Menu.print_footer()


if __name__ == "__main__":
    main()

