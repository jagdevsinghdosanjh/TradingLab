def option_payoff(strike, premium, spot_range, option_type="call", position="sell"):
    payoff = []
    for spot in spot_range:
        if option_type == "call":
            intrinsic = max(spot - strike, 0)
        else:
            intrinsic = max(strike - spot, 0)
        pnl = premium - intrinsic if position == "sell" else intrinsic - premium
        payoff.append(pnl)
    return payoff
