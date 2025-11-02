Websockets
API Requests via Websockets
Some API endpoints can be accessed via websockets. For supported endpoints, you can make requests using either the synchronous or asynchronous client:

Synchronous client: client.ws_<endpoint_name>

Asynchronous client: async_client.ws_<endpoint_name>

Example usage:

# Synchronous
client.ws_get_order_book(symbol="BTCUSDT")

# Asynchronous
await async_client.ws_get_order_book(symbol="BTCUSDT")

Websocket Managers for Streaming Data
There are 2 ways to interact with websockets for streaming data:

with ThreadedWebsocketManager or BinanceSocketManager.

ThreadedWebsocketManager does not require asyncio programming, while BinanceSocketManager does.

ThreadedWebsocketManager function begin with start_, e.g start_ticker_socket while BinanceSocketManager is simply ticker_socket.

Multiple socket connections can be made through either manager.

Only one instance of each socket type will be created, i.e. only one BNBBTC Depth socket can be created and there can be both a BNBBTC Depth and a BNBBTC Trade socket open at once.

Messages are received as dictionary objects relating to the message formats defined in the Binance WebSocket API documentation.

Websockets are setup to reconnect with a maximum of 5 retries with an exponential backoff strategy.

ThreadedWebsocketManager Websocket Usage
Starting sockets on the ThreadedWebsocketManager requires a callback parameter, similar to the old implementations of websockets on python-binance.

ThreadedWebsocketManager takes similar parameters to the Client class as it creates an AsyncClient internally.

For authenticated streams api_key and api_stream are required.

As these use threads start() is required to be called before starting any sockets.

To keep the ThreadedWebsocketManager running, use join() to join it to the main thread.

import time

from binance import ThreadedWebsocketManager

api_key = '<api_key>'
api_secret = '<api_secret>'

def main():

    symbol = 'BNBBTC'

    twm = ThreadedWebsocketManager(api_key=api_key, api_secret=api_secret)
    # start is required to initialise its internal loop
    twm.start()

    def handle_socket_message(msg):
        print(f"message type: {msg['e']}")
        print(msg)

    twm.start_kline_socket(callback=handle_socket_message, symbol=symbol)

    # multiple sockets can be started
    twm.start_depth_socket(callback=handle_socket_message, symbol=symbol)

    # or a multiplex socket can be started like this
    # see Binance docs for stream names
    streams = ['bnbbtc@miniTicker', 'bnbbtc@bookTicker']
    twm.start_multiplex_socket(callback=handle_socket_message, streams=streams)

    twm.join()


if __name__ == "__main__":
   main()

Stop Individual Stream

When starting a stream, a name for that stream will be returned. This can be used to stop that individual stream.

from binance import ThreadedWebsocketManager

symbol = 'BNBBTC'

twm = ThreadedWebsocketManager()
# start is required to initialise its internal loop
twm.start()

def handle_socket_message(msg):
    print(f"message type: {msg['e']}")
    print(msg)

    twm.start_kline_socket(callback=handle_socket_message, symbol=symbol)
depth_stream_name = twm.start_depth_socket(callback=handle_socket_message, symbol=symbol)

# some time later

twm.stop_socket(depth_stream_name)

Stop All Streams

from binance import ThreadedWebsocketManager

twm = ThreadedWebsocketManager()
# start is required to initialise its internal loop
twm.start()

def handle_socket_message(msg):
    print(f"message type: {msg['e']}")
    print(msg)

depth_stream_name = twm.start_depth_socket(callback=handle_socket_message, symbol=symbol)

twm.stop()


Attempting to start a stream after stop is called will not work.

BinanceSocketManager Websocket Usage
Create the manager like so, passing an AsyncClient.

import asyncio
from binance import AsyncClient, BinanceSocketManager


async def main():
    client = await AsyncClient.create()
    bm = BinanceSocketManager(client)
    # start any sockets here, i.e a trade socket
    ts = bm.trade_socket('BNBBTC')
    # then start receiving messages
    async with ts as tscm:
        while True:
            res = await tscm.recv()
            print(res)

    await client.close_connection()

if __name__ == "__main__":

    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())


Set a custom timeout for the websocket connections
# set a timeout of 60 seconds
bm = BinanceSocketManager(client, user_timeout=60)

Manually enter and exit the Asynchronous context manager

ts = bm.trade_socket('BNBBTC')
# enter the context manager
await ts.__aenter__()
# receive a message
msg = await ts.recv()
print(msg)
# exit the context manager
await ts.__aexit__(None, None, None)

Websocket Errors
If an error occurs, a message is sent to the callback to indicate this. The format is:

{
    'e': 'error',
    'type': '<ErrorType>',
    'm': '<Error message>'
}

Where: - ‘e’: Always ‘error’ for error messages. - ‘type’: The type of error encountered (see table below). - ‘m’: A human-readable error message.

Possible Error Types:

Example error handling in your callback:

def process_message(msg):
    if msg.get('e') == 'error':
        print(f"WebSocket error: {msg.get('type')} - {msg.get('m')}")
        # Optionally close and restart the socket, or handle as needed
    else:
        # process message normally

  Notes: - Most connection-related errors will trigger automatic reconnection attempts up to 5 times. - If the queue overflows, consider increasing max_queue_size or processing messages more quickly. - For persistent errors, check your network connection and API credentials.
  
       