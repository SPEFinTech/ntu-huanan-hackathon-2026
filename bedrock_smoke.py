"""Run a minimal Bedrock request using the AWS SDK credential provider chain."""

import argparse
import os
import sys


def main():
    parser = argparse.ArgumentParser(description="Test the workshop Bedrock connection")
    parser.add_argument("--dry-run", action="store_true", help="Validate configuration without calling AWS")
    args = parser.parse_args()
    region = os.environ.get("AWS_REGION", "us-west-2")
    model = os.environ.get("BEDROCK_MODEL_ID", "us.amazon.nova-micro-v1:0")
    if args.dry_run:
        print(f"Region: {region}\nModel: {model}\nConfiguration OK; no AWS request sent.")
        return 0

    try:
        import boto3
        from botocore.exceptions import BotoCoreError, ClientError, NoCredentialsError
    except ImportError:
        print("Install dependencies: python3 -m pip install -r requirements.txt", file=sys.stderr)
        return 1

    try:
        response = boto3.client("bedrock-runtime", region_name=region).converse(
            modelId=model,
            messages=[{"role": "user", "content": [{"text": "Reply with only: OK"}]}],
            inferenceConfig={"maxTokens": 16, "temperature": 0},
        )
    except NoCredentialsError:
        print("AWS credentials unavailable. Use Workshop CloudShell or the organizer's temporary login instructions.", file=sys.stderr)
        return 1
    except ClientError as error:
        print(f"AWS request failed: {error.response.get('Error', {}).get('Code', 'Unknown')}", file=sys.stderr)
        return 1
    except BotoCoreError:
        print("AWS connection failed. Check your connection and temporary session.", file=sys.stderr)
        return 1

    blocks = response.get("output", {}).get("message", {}).get("content", [])
    answer = "\n".join(block["text"] for block in blocks if "text" in block).strip()
    print(answer)
    if answer != "OK":
        print("Request completed, but the response did not match OK.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
