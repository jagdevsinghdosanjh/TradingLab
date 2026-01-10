# core/risk.py

def calculate_position_size(capital, risk_per_trade, stop_loss_points, lot_size=1):
    """
    Calculates how many lots to trade based on risk and stop-loss.
    """
    if stop_loss_points <= 0:
        return 0
    risk_per_lot = stop_loss_points * lot_size
    max_lots = int(risk_per_trade / risk_per_lot)
    return max_lots

def calculate_r_multiple(entry, exit, stop_loss, direction="long"):
    """
    Calculates R-multiple for a trade.
    """
    if direction == "long":
        reward = exit - entry
        risk = entry - stop_loss
    else:
        reward = entry - exit
        risk = stop_loss - entry

    if risk == 0:
        return 0
    return round(reward / risk, 2)
