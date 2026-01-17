# Cloud Run Jobs Example

This program is an example code of Cloud Run Jobs using Python and Docker container. The code employs dependency injection pattern to handle multiple jobs by single entry point.

## Initialization

This project uses uv, so the following command will initialize the necessary Python environment.

```bash
uv sync
```

In addition, you need Cloud SDK and its configuration to try Cloud Run Jobs deployment.

## Cloud Run Jobs deployment

The following command will build docker image, register to Artifact Registry, and deploy it to Cloud Run environment as a Cloud Run Job.

```bash
gcloud builds submit --config=cloudbuild.yaml --substitutions="_PROJECT={your project},_REGION={your region}"
```

## Cloud Run Job execution

```bash
gcloud run jobs execute cloud-run-job-sample --args="--module_name,runner_b,--class_name,JobRunnerB" --region={your region}
```
