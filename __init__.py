#!/home/leo/openclaw-skills/bin/python3
import yfinance as yf
import akshare as ak

def get_stock_price(symbol: str) -> str:
    """
    获取股票实时价格。
    支持格式: 
      - 美股: AAPL, TSLA
      - A股: 600519.SH, 000858.SZ
    """
    try:
        # 尝试用 yfinance (美股/港股)
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period="1d")
        if not hist.empty:
            price = hist['Close'].iloc[-1]
            return f"{symbol} 最新收盘价: ${price:.2f}"
        
        # 如果失败，尝试用 akshare (A股)
        if ".SH" in symbol or ".SZ" in symbol:
            code = symbol.split('.')[0]
            stock_zh_a_spot = ak.stock_zh_a_spot()
            result = stock_zh_a_spot[stock_zh_a_spot['code'] == code]
            if not result.empty:
                price = result['trade'].iloc[0]
                return f"{symbol} 最新价格: ¥{price}"
                
        return f"未找到股票 {symbol} 的数据"
    except Exception as e:
        return f"查询失败: {str(e)}"
