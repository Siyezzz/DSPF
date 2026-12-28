import json
import sys
from decimal import Decimal, localcontext


def select(histories, lookback, top_k):
    with localcontext() as context:
        context.prec = 50
        scores = {symbol: Decimal(values[-1]) / Decimal(values[-1 - lookback]) - 1 for symbol, values in histories.items()}
        return sorted(scores, key=lambda symbol: (-scores[symbol], symbol))[:top_k], scores


if __name__ == "__main__":
    request = json.load(sys.stdin)
    selected, scores = select(request["histories"], request["lookback"], request["top_k"])
    print(json.dumps({"selected": selected, "scores": {key: str(value) for key, value in scores.items()}}, sort_keys=True))
