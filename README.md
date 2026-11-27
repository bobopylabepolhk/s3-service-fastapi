# file-service

This service is responsible for managing files in ___ ecosystem. It provides endpoints for file upload, download, marking for deletion and more.

## Table of Contents

- [Overview](#overview)
- [Setup and Installation](#setup-and-installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Deployment](#deployment)
- [Monitoring and Logging](#monitoring-and-logging)
- [Contributing](#contributing)

## Overview



### Key Features

#### Security
The service ensures secure access and management of files through the following authentication mechanisms:

- **Bearer Token Authentication**: Used for endpoints that involve user-specific operations, ensuring that only authorized users can perform certain actions.
- **Basic Authentication**: Used for service-to-service operations, providing a secure way for backend services to interact with the file service.

#### Usage Scenarios
- **Public File Download**:
A user can download a publicly available file using the /files/public/{uuid_} endpoint without any authentication.

- **Private File Download**:
A user can request a download for a private file using the /files/{uuid_}/request-download endpoint. This returns a one-time access token that can be used to download the file via /files/download-by-token/{token}.

- **File Upload**:
Users and services can upload files to the server, specifying the target S3 folder and optionally an alias for the file.

- **Metadata Management**:
Users can view metadata for a specific file, while services can update the metadata as needed.

- **File Deletion**:
Files can be marked for deletion, either by users or services, to ensure they are properly removed when no longer needed.

## Setup and Installation

### Prerequisites

- PostgreSQL
- AWS S3 Bucket (for file storage)

### Installation

```bash
# Clone the repository
git clone url

# Navigate into the directory
cd file-service

# Install dependencies
pip install -r requirements.txt
```

## Configuration
```
DEPLOYED_URL=http://localhost

POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=file_service_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres

AWS_S3_BUCKET=file-service-prod-v1
AWS_S3_REGION=...
AWS_ACCESS_KEY_ID=...
AWS_SECRET_ACCESS_KEY=...

PERMISSIONS_CACHE_STD_TTL=300
```


## Usage

```
sh ./scripts/start-dev.sh 
```

## API Endpoints

The API doc is available at the following endpoints:
- http://localhost/api/file/docs

## Deployment

Our FastAPI application supports two deployment flows: automatic deployment to a staging environment on `dev` branch pushes and a semi-manual deployment to production from the `master` branch.

### 1. Automatic Deployment to Staging (Dev Branch)

- **Trigger**: A push to the `dev` branch.
- **Process**:
  1. **Build**: The application image is automatically built.
  2. **Push**: The image is then pushed to AWS Elastic Container Registry (ECR).
  3. **Deploy**: The new image is automatically deployed to the staging environment.

This flow ensures continuous integration and deployment (CI/CD) for testing and development, providing a seamless way to validate changes in a controlled environment.

#### 2. Semi-Manual Deployment to Production (Master Branch)

- **Trigger**: A push to the `master` branch.
- **Process**:
  1. **Build**: The application image is built and pushed to AWS ECR.
  2. **Manual Step**: Deployment to the production environment requires a manual trigger ("push of a button") to proceed with the release.

This semi-manual approach allows for additional verification and control before deploying updates to the production environment, ensuring stability and readiness for end-users.

By leveraging these deployment strategies, we maintain agility in development and robustness in production deployments.

## Monitoring and Logging

Our FastAPI application is equipped with a comprehensive logging and monitoring system that leverages both a custom logger and AWS CloudWatch.

### Logging

1. **Custom Logger**:
   - **Purpose**: Captures detailed application events, including debug information, operational logs, and error messages.
   - **Log Levels**: Includes DEBUG, INFO, WARNING, ERROR, and CRITICAL to differentiate the severity of logs.
   - **Usage**: Integrated throughout the application to log relevant activities and issues.

2. **Docker Integration**:
   - The application runs in a Docker container, where all logs (stdout and stderr) are captured and sent to AWS CloudWatch. This ensures centralized logging for easy access and analysis.

### Monitoring with AWS CloudWatch

1. **Log Aggregation**:
   - All application logs are collected and viewable in AWS CloudWatch. This centralized logging facilitates efficient log analysis and issue resolution.

2. **Metrics and Alerts**:
   - CloudWatch enables the creation of custom metrics and alerts. This helps in monitoring the application's health and performance proactively and receiving notifications for any critical issues.

3. **Dashboards**:
   - Customizable dashboards in CloudWatch provide a visual overview of key metrics and logs, aiding in quick assessment and monitoring of the application’s status.

### Accessing Logs

To view logs in AWS CloudWatch:
1. Log in to the AWS Management Console.
2. Navigate to the CloudWatch service.
3. Go to the **Logs** section and select the relevant log group for our FastAPI application.
4. Choose a log stream to inspect detailed logs.

This setup ensures comprehensive monitoring and logging, helping maintain the application's performance and reliability.

## Contributing

Contributing to our projects is not only a vital part of our workflow but also a fantastic way to enhance your skills and grow as a developer. This guide will help you understand our process and ensure your contributions are effective and aligned with our standards.

### Effort Estimation

Understanding the estimated effort required for tasks is crucial for planning and managing your work. Here’s how we categorize effort:

- **XXS (Extra Extra Small)**: ~2 hours
- **XS (Extra Small)**: ~4 hours
- **S (Small)**: 1 day
- **M (Medium)**: 3 days
- **L (Large)**: 5 days
- **XL (Extra Large)**: More than 5 days

These estimations help in assigning appropriate timelines and ensuring efficient workflow management.

### Branching and Commit Rules

To maintain a clean and organized codebase, we follow specific branching and commit guidelines:

1. **Branching from `origin/dev`**:

   - Always create task branches from the `origin/dev` branch.
   - This ensures that you’re working with the latest development code.

2. **Branch Naming Conventions**:

   - **Features**: If your task is a feature or isn't tagged, start the branch name with `feat/`.
   - **Bugs**: If your task is tagged as a bug, start the branch name with `fix/`.
   - **Naming Details**: Include a unique and comprehensible extract from the task title or relevant information. Use precise technical terms.

3. **Commit Messages**:

   - Use **Conventional Commits** to structure your commit messages.
   - This format ensures clarity and consistency in our commit history.
   - Examples include: `feat: add user login feature`.

4. **Commit Frequency**:
   - There is no strict limit on the number of commits per branch.
   - However, keep your commits meaningful and concise.

### Pull Request (PR) Process

Once you’ve completed your task, follow these steps to submit your work for review:

1. **Create a PR in GitHub**:

   - After pushing your branch, open a Pull Request (PR) in GitHub.
   - Ensure the PR title and description are clear and descriptive of the changes.

2. **Reviewer Assignment**:

   - Assign `@Nazar Kalinichenko` as the reviewer for your PR.
   - This ensures that the PR is reviewed and merged promptly.

3. **Self-Assignment and Tagging**:

   - Tag your PR appropriately in GitHub.
   - Assign yourself to the PR to indicate ownership and responsibility.

4. **Linking PR to Task**:

   - Attach the PR link to the corresponding task in Asana.
   - Typically, one task should correspond to one PR.
   - If multiple PRs are necessary, link the most relevant PR to the task and list all others in a comment.

5. **Task Status Update**:
   - Change the task status to **'Under Review'** in Asana once the PR is created.

### Handling Task Returns

If your task is returned with a **'Needs Fix'** status:

1. **New Branch for Fixes**:

   - Consider creating a new branch with a more granular name and prefix to reflect the specific fixes needed.
   - Example: `fix/404-refresh-hotfix`.

2. **Continuing in the Same Branch**:

   - If the required fixes are minor and you believe you can address them in the initial branch, you may continue working there.

3. **Flexibility**:
   - The key is to maintain clarity and keep the work concise, whether you choose a new branch or continue in the existing one.

### General Tips

- **Communication**: Don’t hesitate to ask for help or clarification from your team.
- **Documentation**: Ensure your code is well-documented and follows our coding standards.
- **Quality**: Aim for high-quality, tested code to reduce the need for revisions.

By adhering to these guidelines, you contribute to a smoother workflow and a more maintainable codebase. We look forward to your valuable contributions!
