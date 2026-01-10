class Trade:
    def __init__(self, symbol, direction, entry, stop_loss, target, quantity):
        self.symbol = symbol
        self.direction = direction
        self.entry = entry
        self.stop_loss = stop_loss
        self.target = target
        self.quantity = quantity
