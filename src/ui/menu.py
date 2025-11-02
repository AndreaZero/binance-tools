"""
UI module for interactive menu and symbol selection
"""
from typing import List, Optional, Tuple
from src.utils.colors import Colors


class Menu:
    """Manages the application's interactive menu"""
    
    # Popular symbols available with names
    POPULAR_SYMBOLS = [
        ("BTCUSDT", "Bitcoin"),
        ("ETHUSDT", "Ethereum"),
        ("BNBUSDT", "Binance Coin"),
        ("SOLUSDT", "Solana"),
        ("ADAUSDT", "Cardano"),
        ("DOGEUSDT", "Dogecoin"),
        ("XRPUSDT", "Ripple"),
        ("DOTUSDT", "Polkadot"),
        ("MATICUSDT", "Polygon"),
        ("AVAXUSDT", "Avalanche"),
        ("LINKUSDT", "Chainlink"),
        ("LTCUSDT", "Litecoin"),
        ("UNIUSDT", "Uniswap"),
        ("ATOMUSDT", "Cosmos"),
        ("ETCUSDT", "Ethereum Classic"),
    ]
    
    @staticmethod
    def clear_screen():
        """Clear the screen"""
        import os
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def print_header(title: str = "Binance Stream Monitor"):
        """Print program header"""
        print(f"\n{Colors.CYAN}{Colors.BOLD}{'='*80}{Colors.RESET}")
        print(f"{Colors.CYAN}{Colors.BOLD}  {title}{Colors.RESET}")
        print(f"{Colors.CYAN}{Colors.BOLD}{'='*80}{Colors.RESET}\n")
    
    @staticmethod
    def print_separator():
        """Print a separator"""
        print(f"{Colors.DIM}{'-'*80}{Colors.RESET}\n")
    
    @staticmethod
    def print_footer(message: str = "Stream stopped. Goodbye!"):
        """Print footer"""
        print(f"\n{Colors.DIM}{'-'*80}{Colors.RESET}")
        print(f"{Colors.YELLOW}{message}{Colors.RESET}\n")
    
    @staticmethod
    def show_symbol_menu() -> Optional[str]:
        """
        Show menu to select a symbol
        
        Returns:
            Selected symbol or None if cancelled
        """
        Menu.clear_screen()
        Menu.print_header("Symbol Selection")
        
        print(f"{Colors.WHITE}{Colors.BOLD}Available popular symbols:{Colors.RESET}\n")
        
        # Show symbols with names
        for idx, (symbol, name) in enumerate(Menu.POPULAR_SYMBOLS, 1):
            print(f"  {Colors.CYAN}{idx:2d}.{Colors.RESET} {Colors.MAGENTA}{symbol:<12}{Colors.RESET} - {Colors.WHITE}{name}{Colors.RESET}")
        
        print(f"\n  {Colors.CYAN}{len(Menu.POPULAR_SYMBOLS) + 1:2d}.{Colors.RESET} {Colors.YELLOW}Enter custom symbol{Colors.RESET}")
        print(f"  {Colors.CYAN}{len(Menu.POPULAR_SYMBOLS) + 2:2d}.{Colors.RESET} {Colors.RED}Exit{Colors.RESET}")
        
        Menu.print_separator()
        
        while True:
            try:
                choice = input(f"{Colors.WHITE}Select an option [{Colors.CYAN}1-{len(Menu.POPULAR_SYMBOLS) + 2}{Colors.RESET}{Colors.WHITE}]: {Colors.RESET}").strip()
                
                if not choice:
                    continue
                
                choice_num = int(choice)
                
                if 1 <= choice_num <= len(Menu.POPULAR_SYMBOLS):
                    return Menu.POPULAR_SYMBOLS[choice_num - 1][0]  # Return only the symbol
                elif choice_num == len(Menu.POPULAR_SYMBOLS) + 1:
                    # Custom symbol
                    custom_symbol = input(f"{Colors.WHITE}Enter symbol (e.g., BTCUSDT): {Colors.RESET}").strip().upper()
                    if custom_symbol:
                        return custom_symbol
                    else:
                        print(f"{Colors.RED}Invalid symbol!{Colors.RESET}\n")
                elif choice_num == len(Menu.POPULAR_SYMBOLS) + 2:
                    return None
                else:
                    print(f"{Colors.RED}Invalid option!{Colors.RESET}\n")
                    
            except ValueError:
                print(f"{Colors.RED}Enter a valid number!{Colors.RESET}\n")
            except KeyboardInterrupt:
                return None
    
    @staticmethod
    def show_stream_options() -> Tuple[bool, bool]:
        """
        Show options to select which streams to activate
        
        Returns:
            Tuple (enable_trade, enable_ticker)
        """
        Menu.print_header("Stream Selection")
        
        print(f"{Colors.WHITE}{Colors.BOLD}Which streams do you want to activate?{Colors.RESET}\n")
        print(f"  {Colors.CYAN}1.{Colors.RESET} {Colors.GREEN}✓{Colors.RESET} Trade Stream (real-time transactions)")
        print(f"  {Colors.CYAN}2.{Colors.RESET} {Colors.GREEN}✓{Colors.RESET} Ticker Stream (price and statistics)")
        print(f"  {Colors.CYAN}3.{Colors.RESET} Both (recommended)")
        print(f"  {Colors.CYAN}4.{Colors.RESET} {Colors.RED}Exit{Colors.RESET}")
        
        Menu.print_separator()
        
        while True:
            try:
                choice = input(f"{Colors.WHITE}Select an option [{Colors.CYAN}1-4{Colors.RESET}{Colors.WHITE}]: {Colors.RESET}").strip()
                
                if not choice:
                    continue
                
                choice_num = int(choice)
                
                if choice_num == 1:
                    return (True, False)
                elif choice_num == 2:
                    return (False, True)
                elif choice_num == 3:
                    return (True, True)
                elif choice_num == 4:
                    return (None, None)
                else:
                    print(f"{Colors.RED}Invalid option!{Colors.RESET}\n")
                    
            except ValueError:
                print(f"{Colors.RED}Enter a valid number!{Colors.RESET}\n")
            except KeyboardInterrupt:
                return (None, None)
    
    @staticmethod
    def show_streaming_header(symbol: str, trade_enabled: bool, ticker_enabled: bool):
        """Show header during streaming"""
        Menu.clear_screen()
        Menu.print_header("Binance Stream Monitor")
        
        print(f"{Colors.WHITE}{Colors.BOLD}Configuration:{Colors.RESET}")
        print(f"  Symbol: {Colors.MAGENTA}{Colors.BOLD}{symbol}{Colors.RESET}")
        
        streams_active = []
        if trade_enabled:
            streams_active.append(f"{Colors.GREEN}Trade{Colors.RESET}")
        if ticker_enabled:
            streams_active.append(f"{Colors.GREEN}Ticker{Colors.RESET}")
        
        streams_str = " | ".join(streams_active) if streams_active else f"{Colors.RED}None{Colors.RESET}"
        print(f"  Active streams: {streams_str}")
        
        print(f"\n{Colors.YELLOW}Press Ctrl+C to stop{Colors.RESET}\n")
        Menu.print_separator()
    
    @staticmethod
    def show_startup_status(trade_stream: Optional[str], ticker_stream: Optional[str]):
        """Show stream startup status"""
        print(f"{Colors.WHITE}{Colors.BOLD}Starting streams...{Colors.RESET}\n")
        
        if trade_stream:
            print(f"  {Colors.GREEN}✓{Colors.RESET} Trade stream started")
        else:
            print(f"  {Colors.RED}✗{Colors.RESET} Error starting trade stream")
        
        if ticker_stream:
            print(f"  {Colors.GREEN}✓{Colors.RESET} Ticker stream started")
        else:
            print(f"  {Colors.RED}✗{Colors.RESET} Error starting ticker stream")
        
        print()

