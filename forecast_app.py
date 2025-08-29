import argparse
from typing import List
import numpy as np
from sklearn.linear_model import LinearRegression

def forecast(values: List[float], steps: int = 1) -> List[float]:
    """Generate future predictions for a numeric series using linear regression."""
    X = np.arange(len(values)).reshape(-1, 1)
    y = np.array(values)
    model = LinearRegression().fit(X, y)
    future = np.arange(len(values), len(values) + steps).reshape(-1, 1)
    predictions = model.predict(future)
    return predictions.tolist()

def main() -> None:
    parser = argparse.ArgumentParser(description="Aplicação simples de prognósticos de IA")
    parser.add_argument("values", nargs="+", type=float, help="valores históricos da série")
    parser.add_argument("--steps", type=int, default=1, help="número de passos futuros a prever")
    args = parser.parse_args()
    preds = forecast(args.values, args.steps)
    print("Previsões:", ", ".join(f"{p:.2f}" for p in preds))

if __name__ == "__main__":
    main()
