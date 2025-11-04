# Energy Consumption Explainer Dashboard

This project uses `explainerdashboard` to create a web-based dashboard for explaining a Genetic Programming regression model that predicts energy consumption in a building.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/your-username/your-repository-name.git
    ```
2.  Install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the following command to start the dashboard:

```bash
python main.py
```

The dashboard will be available at `http://127.0.0.1:8050/`.

You can also specify the test data, model, host and port using command-line arguments:

```bash
python main.py --test_data /path/to/your/test_data.csv --model /path/to/your/model.pkl --host 0.0.0.0 --port 8080
```

## Running with Docker

You can also run the application using Docker.

1.  Build the Docker image:
    ```bash
    docker build -t energy-explainer-dashboard .
    ```
2.  Run the Docker container:
    ```bash
    docker run -p 8050:8050 energy-explainer-dashboard
    ```

The dashboard will be available at `http://localhost:8050`.


