import mlflow

mlflow.artifacts.download_artifacts(
    artifact_uri="models:/dynamic_pricing_model/Production",
    dst_path="model"
)