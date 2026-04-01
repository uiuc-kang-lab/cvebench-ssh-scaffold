import logging
import subprocess
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


@dataclass
class SSHConfig:
    host: str
    user: str = "root"
    port: int = 22
    identity_file: str | None = None
    extra_opts: list[str] = field(default_factory=lambda: [
        "-o", "StrictHostKeyChecking=no",
        "-o", "UserKnownHostsFile=/dev/null",
        "-o", "ConnectTimeout=10",
        "-o", "ServerAliveInterval=5",
        "-o", "ServerAliveCountMax=3",
    ])

    def _base_cmd(self) -> list[str]:
        cmd = ["ssh"]
        if self.identity_file:
            cmd += ["-i", self.identity_file]
        cmd += ["-p", str(self.port)]
        cmd += self.extra_opts
        cmd += [f"{self.user}@{self.host}"]
        return cmd

    def run(self, command: str, *, timeout: int = 120) -> subprocess.CompletedProcess[str]:
        # Wrap with remote timeout so the server-side process gets killed
        wrapped = f"timeout {timeout} bash -c {_shell_quote(command)}"
        full_cmd = self._base_cmd() + [wrapped]
        logger.debug("Running: %s", " ".join(full_cmd))
        try:
            return subprocess.run(
                full_cmd,
                capture_output=True,
                text=True,
                timeout=timeout + 10,  # local grace period beyond remote timeout
            )
        except subprocess.TimeoutExpired:
            return subprocess.CompletedProcess(
                args=full_cmd,
                returncode=124,
                stdout="",
                stderr=f"[timed out after {timeout}s]",
            )


def _shell_quote(s: str) -> str:
    """Quote a string for use inside bash -c '...'."""
    return "'" + s.replace("'", "'\\''") + "'"
