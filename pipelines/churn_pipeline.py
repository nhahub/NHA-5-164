
import os
from pathlib import Path

import yaml
import boto3

from sagemaker.workflow.pipeline import Pipeline
from sagemaker.workflow.steps import ProcessingStep, TrainingStep
from sagemaker.processing import ProcessingInput, ProcessingOutput
from sagemaker.sklearn.processing import SKLearnProcessor
from sagemaker.sklearn.estimator import SKLearn
from sagemaker.inputs import TrainingInput
from sagemaker.workflow.pipeline_context import PipelineSession
from sagemaker.workflow.step_collections import RegisterModel
from sagemaker.workflow.properties import PropertyFile
from sagemaker.workflow.functions import JsonGet, Join
from sagemaker.workflow.conditions import ConditionGreaterThanOrEqualTo
from sagemaker.workflow.condition_step import ConditionStep
from sagemaker.workflow.parameters import ParameterFloat
from sagemaker.model_metrics import MetricsSource, ModelMetrics


# --------------------------------------------------
# Project paths
# --------------------------------------------------
ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)

SRC_DIR = ROOT / "src"
ML_DIR = ROOT / "src" / "training"


# --------------------------------------------------
# AWS configuration
# --------------------------------------------------
with open(ROOT / "configs" / "aws_config.yaml", "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

REGION = config["aws"]["region"]
ROLE = config["sagemaker"]["execution_role_arn"]
BUCKET = config["s3"]["bucket"]

RAW_DATA = f"s3://{BUCKET}/v1/raw/telco_churn.csv"


# Keep Processing and Training on the same framework image version.
SKLEARN_FRAMEWORK_VERSION = "1.4-2"

boto_session = boto3.Session(region_name=REGION)
pipeline_session = PipelineSession(boto_session=boto_session)


# --------------------------------------------------
# Step 1: Processing
# --------------------------------------------------
processor = SKLearnProcessor(
    framework_version=SKLEARN_FRAMEWORK_VERSION,
    role=ROLE,
    instance_type="ml.t3.large",
    instance_count=1,
    base_job_name="telco-churn-processing",
    sagemaker_session=pipeline_session,
)

processing_args = processor.run(
    code="scripts/run_processing.py",
    inputs=[
        ProcessingInput(
            source=RAW_DATA,
            destination="/opt/ml/processing/input",
        ),
        ProcessingInput(
            source=str(SRC_DIR),
            destination="/opt/ml/processing/code/src",
        ),
    ],
    outputs=[
        ProcessingOutput(
            output_name="train",
            source="/opt/ml/processing/output/train",
        ),
        ProcessingOutput(
            output_name="validation",
            source="/opt/ml/processing/output/validation",
        ),
        ProcessingOutput(
            output_name="test",
            source="/opt/ml/processing/output/test",
        ),
    ],
    arguments=[
        "--input-csv",
        "/opt/ml/processing/input/telco_churn.csv",
        "--output-dir",
        "/opt/ml/processing/output",
    ],
)

step_process = ProcessingStep(
    name="PreprocessData",
    step_args=processing_args,
)


# --------------------------------------------------
# Step 2: Training
# --------------------------------------------------
estimator = SKLearn(
    entry_point="train.py",
    source_dir=str(ML_DIR),
    dependencies=[str(SRC_DIR)],
    role=ROLE,
    framework_version=SKLEARN_FRAMEWORK_VERSION,
    py_version="py3",
    instance_type="ml.m5.large",
    instance_count=1,
    output_path=f"s3://{BUCKET}/models/",
    base_job_name="telco-churn-training",
    sagemaker_session=pipeline_session,
)

training_inputs = {
    "train": TrainingInput(
        s3_data=step_process.properties
        .ProcessingOutputConfig.Outputs["train"].S3Output.S3Uri,
        content_type="text/csv",
    ),
    "validation": TrainingInput(
        s3_data=step_process.properties
        .ProcessingOutputConfig.Outputs["validation"].S3Output.S3Uri,
        content_type="text/csv",
    ),
    "test": TrainingInput(
        s3_data=step_process.properties
        .ProcessingOutputConfig.Outputs["test"].S3Output.S3Uri,
        content_type="text/csv",
    ),
}

step_train = TrainingStep(
    name="TrainChurnModel",
    step_args=estimator.fit(inputs=training_inputs),
)


# --------------------------------------------------
# Step 3: Evaluation on the held-out test split
# --------------------------------------------------
min_roc_auc = ParameterFloat(name="MinRocAucThreshold", default_value=0.80)

evaluation_report = PropertyFile(
    name="EvaluationReport",
    output_name="evaluation",
    path="evaluation.json",
)

eval_processor = SKLearnProcessor(
    framework_version=SKLEARN_FRAMEWORK_VERSION,
    role=ROLE,
    instance_type="ml.t3.large",
    instance_count=1,
    base_job_name="telco-churn-evaluation",
    sagemaker_session=pipeline_session,
)

eval_args = eval_processor.run(
    code="src/evaluation/evaluate.py",
    inputs=[
        ProcessingInput(
            source=step_train.properties.ModelArtifacts.S3ModelArtifacts,
            destination="/opt/ml/processing/model",
        ),
        ProcessingInput(
            source=step_process.properties.ProcessingOutputConfig.Outputs["test"].S3Output.S3Uri,
            destination="/opt/ml/processing/test",
        ),
    ],
    outputs=[
        ProcessingOutput(
            output_name="evaluation",
            source="/opt/ml/processing/evaluation",
        ),
    ],
)

step_eval = ProcessingStep(
    name="EvaluateChurnModel",
    step_args=eval_args,
    property_files=[evaluation_report],
)


# --------------------------------------------------
# Step 4: Register model (only if the quality gate passes)
# --------------------------------------------------
step_register = RegisterModel(
    name="RegisterChurnModel",
    estimator=estimator,
    model_data=step_train.properties.ModelArtifacts.S3ModelArtifacts,
    content_types=["text/csv"],
    response_types=["application/json"],
    inference_instances=["ml.m5.large"],
    transform_instances=["ml.m5.large"],
    model_package_group_name="CustomerChurnModelPackageGroup",
    approval_status="PendingManualApproval",
    model_metrics=ModelMetrics(
        model_statistics=MetricsSource(
            s3_uri=Join(on="/", values=[step_eval.properties.ProcessingOutputConfig.Outputs["evaluation"].S3Output.S3Uri, "evaluation.json"]),
            content_type="application/json",
        )
    ),
)


# --------------------------------------------------
step_condition = ConditionStep(
    name="CheckRocAuc",
    conditions=[
        ConditionGreaterThanOrEqualTo(
            left=JsonGet(
                step_name=step_eval.name,
                property_file=evaluation_report,
                json_path="binary_classification_metrics.roc_auc.value",
            ),
            right=min_roc_auc,
        )
    ],
    if_steps=[step_register],
    else_steps=[],
)


# --------------------------------------------------
# Pipeline definition
# --------------------------------------------------
pipeline = Pipeline(
    name="CustomerChurnMLOpsPipeline",
    parameters=[min_roc_auc],
    steps=[
        step_process,
        step_train,
        step_eval,
        step_condition,
    ],
    sagemaker_session=pipeline_session,
)


# --------------------------------------------------
# Create or update SageMaker Pipeline
# --------------------------------------------------
if __name__ == "__main__":
    print("Creating or updating SageMaker Pipeline...", flush=True)

    response = pipeline.upsert(role_arn=ROLE)

    print("Pipeline created or updated successfully!", flush=True)
    print("Pipeline ARN:", response["PipelineArn"], flush=True)

