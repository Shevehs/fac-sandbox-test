import subprocess


def run(cmd):
    return subprocess.call(cmd, shell=True)  # noqa: S602  # nosec
