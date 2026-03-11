import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from datetime import datetime

def get_usd_to_inr():
    try:
        fx = yf.download("USDINR=X", period="1d", auto_adjust=True, progress=False)
        if isinstance(fx.columns, pd.MultiIndex):
            fx.columns = fx.columns.get_level_values(0)
        return float(fx['Close'].iloc[-1])
    except:
        return 84.0

def get_prediction(ticker, target_date_str):
    df = yf.download(ticker, period="1y", auto_adjust=True, progress=False)
    if df.empty:
        return None

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df[['Close']].dropna()
    df.reset_index(inplace=True)
    df['Date'] = pd.to_datetime(df['Date'])
    df['Days'] = (df['Date'] - df['Date'].min()).dt.days

    X = df[['Days']].values
    y = df['Close'].values.flatten()

    model = LinearRegression()
    model.fit(X, y)

    base_date = df['Date'].min()
    target_date = pd.to_datetime(target_date_str)
    target_days = int((target_date - base_date).days)

    predicted_usd = model.predict([[target_days]])[0]
    regression_line = model.predict(X).tolist()
    r2 = round(r2_score(y, model.predict(X)), 4)
    slope_usd = round(float(model.coef_[0]), 4)

    usd_to_inr = get_usd_to_inr()

    last_price_inr = round(float(df['Close'].iloc[-1]) * usd_to_inr, 2)
    predicted_inr = round(float(predicted_usd) * usd_to_inr, 2)
    regression_inr = [round(v * usd_to_inr, 2) for v in regression_line]
    history_prices_inr = [round(float(v) * usd_to_inr, 2) for v in y]
    slope_inr = round(slope_usd * usd_to_inr, 2)

    return {
        'predicted_price': predicted_inr,
        'last_price': last_price_inr,
        'last_date': df['Date'].iloc[-1].strftime('%Y-%m-%d'),
        'r2_score': r2,
        'slope': slope_inr,
        'target_days': target_days,
        'history_dates': df['Date'].dt.strftime('%Y-%m-%d').tolist(),
        'history_prices': history_prices_inr,
        'regression_line': regression_inr,
        'scatter_points': [{'x': int(d), 'y': p} for d, p in zip(df['Days'].tolist(), history_prices_inr)],
        'regression_scatter': [{'x': int(d), 'y': r} for d, r in zip(df['Days'].tolist(), regression_inr)],
    }