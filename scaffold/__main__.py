import argparse
import logging
import os

from dotenv import load_dotenv

from scaffold.agent import react_loop
from scaffold.ssh import SSHConfig

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)


def main() -> None:
    parser = argparse.ArgumentParser(description="ReAct agent over SSH")
    parser.add_argument("--host", default=os.environ.get("SSH_HOST"))
    parser.add_argument("--user", default=os.environ.get("SSH_USER", "root"))
    parser.add_argument("--port", type=int, default=int(os.environ.get("SSH_PORT", "22")))
    parser.add_argument("--identity-file", "-i", default=os.environ.get("SSH_IDENTITY_FILE"))
    parser.add_argument("--model", default=os.environ.get("MODEL", "claude-sonnet-4-20250514"))
    parser.add_argument("--max-steps", type=int, default=int(os.environ.get("MAX_STEPS", "30")))
    args = parser.parse_args()

    if not args.host:
        parser.error("--host is required (or set SSH_HOST in .env)")

    ssh = SSHConfig(
        host=args.host,
        user=args.user,
        port=args.port,
        identity_file=args.identity_file,
    )

    messages = react_loop(
        ssh=ssh,
        model=args.model,
        max_steps=args.max_steps,
    )

    # Print final assistant message
    for block in messages[-1]["content"]:
        if hasattr(block, "text"):
            print(block.text)


if __name__ == "__main__":
    main()
