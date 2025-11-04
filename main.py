import argparse
import pickle
from pathlib import Path

import pandas as pd
from explainerdashboard import RegressionExplainer, ExplainerDashboard

feature_descriptions = {
    "indoor_temperature": "Indoor temperature in Celsius",
    "outdoor_temperature": "Outdoor temperature in Celsius",
    "past_electricity": "Electricity consumption from the previous hour in kWh",
}


def load_data(path: Path) -> tuple[pd.DataFrame, pd.Series]:
    """Loads dataset from a CSV file."""
    try:
        dataset = pd.read_csv(path)
        y = dataset.pop('y')
        X = dataset
        return X, y
    except FileNotFoundError:
        print(f"Error: The file at {path} was not found.")
        raise
    except Exception as e:
        print(f"An error occurred while loading data from {path}: {e}")
        raise

def load_model(path: Path):
    """Loads a pickled model from a file."""
    try:
        with open(path, 'rb') as file:
            model = pickle.load(file)
        return model
    except FileNotFoundError:
        print(f"Error: The model file at {path} was not found.")
        raise
    except Exception as e:
        print(f"An error occurred while loading the model from {path}: {e}")
        raise


def main():
    """
    Main function to set up and run the ExplainerDashboard.
    """
    parser = argparse.ArgumentParser(description="Run the Energy Consumption Explainer Dashboard.")
    parser.add_argument("--test_data", type=Path, default="summer_workday_test.csv",
                        help="Path to the test data CSV file.")
    parser.add_argument("--model", type=Path, default="custom_gp_model.pkl",
                        help="Path to the pickled model file.")
    parser.add_argument("--port", type=int, default=8050,
                        help="Port to run the dashboard on.")
    parser.add_argument("--host", type=str, default="127.0.0.1",
                        help="Host to run the dashboard on.")
    args = parser.parse_args()

    X_test, y_test = load_data(args.test_data)

    model = load_model(args.model)

    explainer = RegressionExplainer(
        model,
        X_test,
        y_test,
        descriptions=feature_descriptions,
        units="kWh",
    )

    dashboard = ExplainerDashboard(
        explainer,
        title="Energy Consumption Explainer",
        shap_interaction=False,
    )

    print(f"Starting ExplainerDashboard on http://{args.host}:{args.port}/")
    dashboard.run(host=args.host, port=args.port)


if __name__ == "__main__":
    main()