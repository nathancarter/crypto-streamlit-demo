import streamlit as st

st.title("Cryptocurrency data explorer")

crypto = st.selectbox(
    "Choose a cryptocurrency:",
    [
        'BTC', 'ETH', 'USDT', 'XRP', 'BNB', 'USDC',
        'SOL', 'TRX', 'DOGE', 'HYPE', 'LEO', 'BCH',
        'ADA', 'XMR', 'LINK', 'ZEC', 'CC', 'XLM',
        'DAI', 'M', 'USD1', 'LTC', 'AVAX', 'HBAR',
        'USDe', 'SUI', 'SHIB', 'PYUSD', 'TON', 'CRO',
        'TAO', 'XAUt', 'USDG', 'WLFI', 'PAXG', 'MNT',
        'DOT', 'UNI', 'SKY', 'PI', 'NEAR', 'OKB',
        'ASTER', 'RLUSD', 'PEPE', 'AAVE', 'USDD', 'BGB',
        'ICP', 'ETC', 'ONDO', 'DEXE', 'KCS', 'U',
        'ALGO', 'ATOM', 'POL', 'RENDER', 'ENA', 'KAS',
        'MORPHO', 'QNT', 'WLD', 'GT', 'STABLE', 'APT',
        'ARB', 'FIL', 'JST', 'JUP', 'FLR', 'VET',
        'PENGU', 'XDC', 'TRUMP', 'PUMP', 'NEXO', 'NIGHT',
        'BONK', 'CHZ', 'TUSD', 'CAKE', 'ZRO', 'FET',
        'EDGE', 'VIRTUAL', 'SIREN', 'DASH', 'EURC', 'AERO',
        'VVV', 'SEI', 'FDUSD', 'STX', 'H', 'XTZ',
        'ZBCN', 'MON', 'ETHFI', 'INJ', 'SPX', 'SUN',
        '币安人生', 'LUNC', 'CRV', 'IMX', 'DCR', 'LDO',
        'GNO', 'NFT', 'TIA', 'BTT', 'BSV', 'CFX',
        'FLOKI', '2Z', 'KAIA', 'SYRUP', 'JASMY', 'PYTH',
        'GRT', 'OP', 'KITE', 'IOTA', 'XCN', 'AXS',
        'ENS', 'SAND', 'STRK', 'PENDLE', 'COMP', 'LIT',
        'THETA', 'RAVE', 'NEO', 'FARTCOIN', 'TEL', 'RAY',
        'GENIUS', 'TWT', 'HNT', 'MANA', 'IP', 'VSN',
        'SFP', 'RUNE', 'WIF', 'XPL', 'SKYAI', 'CVX',
        'WAL', 'MX', 'FF', 'GALA', 'JTO', 'BAT',
        'DEEP', 'CHIP', 'TRAC', 'AB', 'ZK', 'A',
        'XEC', 'AKT', 'B', 'STG', 'GLM', '1INCH',
        'SENT', 'FLUID', 'BEAT', 'S', 'RIVER', 'DYDX',
        'AR', 'EGLD', 'EIGEN', 'ENJ', 'CFG', 'RSR',
        'ATH', '0G', 'WEMIX', 'MELANIA', 'AWE', 'SNX',
        'ZEN', 'GAS', 'CHEEMS', 'APE', 'LPT', 'COW',
        'SAFE', 'BEAM', 'KAITO', 'YFI', 'FORM', 'SPK',
        'ICNT', 'ZRX',
    ],
)

import requests
import pandas as pd

def get_crypto_prices(symbol):
    url = f"https://data.alpaca.markets/v1beta3/crypto/us/bars?symbols={symbol}%2FUSD&timeframe=1Min&limit=1000&sort=asc"
    headers = {"accept": "application/json"}
    response = requests.get(url, headers=headers)
    df = pd.DataFrame(response.json()['bars'][f'{symbol}/USD'])
    df = df[['t','o','h','l','c','n','v','vw']]
    df.columns = [
        'Timestamp',
        'Opening price',
        'High price',
        'Low price',
        'Closing price',
        'Bar volume',
        'Trade count',
        'Volume weighted average price',
    ]
    df[['Opening price','High price','Low price','Closing price','Volume weighted average price']] = \
        df[['Opening price','High price','Low price','Closing price','Volume weighted average price']].round(2)
    df['Timestamp'] = pd.to_datetime(df['Timestamp'])
    return df

df = get_crypto_prices(crypto)
st.write(df)

column = st.selectbox(
    "Choose a variable to plot:",
    df.columns[1:]
)

st.line_chart(data=df, x='Timestamp', y=column)
