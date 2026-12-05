"""Start an execution of the churn SageMaker pipeline and follow it until it finishes."""
import argparse
import sys
import time

import boto3


def run(pipeline_name: str, region: str, wait: bool = True, poll_seconds: int = 30) -> int:
    sm = boto3.client("sagemaker", region_name=region)
    arn = sm.start_pipeline_execution(PipelineName=pipeline_name)["PipelineExecutionArn"]
    print(f"Started execution: {arn}")
    if not wait:
        return 0

    last_status = {}
    while True:
        status = sm.describe_pipeline_execution(PipelineExecutionArn=arn)["PipelineExecutionStatus"]
        steps = sm.list_pipeline_execution_steps(PipelineExecutionArn=arn)["PipelineExecutionSteps"]
        for step in reversed(steps):
            name, step_status = step["StepName"], step["StepStatus"]
            if last_status.get(name) != step_status:
                last_status[name] = step_status
                print(f"  {name}: {step_status}")
                if step_status == "Failed":
                    print(f"    reason: {step.get('FailureReason', 'n/a')}")
        if status in ("Succeeded", "Failed", "Stopped"):
            print(f"Execution finished: {status}")
            return 0 if status == "Succeeded" else 1
        time.sleep(poll_seconds)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the churn SageMaker pipeline.")
    parser.add_argument("--pipeline-name", default="CustomerChurnMLOpsPipeline")
    parser.add_argument("--region", default="us-east-1")
    parser.add_argument("--no-wait", action="store_true", help="Start the execution and exit.")
    args = parser.parse_args()
    sys.exit(run(args.pipeline_name, args.region, wait=not args.no_wait))