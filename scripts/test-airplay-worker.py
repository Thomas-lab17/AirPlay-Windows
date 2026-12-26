"""Run with Windows beacon Python against a staged AirPlay-Windows.exe."""

import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import time

root = Path(__file__).resolve().parents[1]
exe = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / 'release/AirPlay-Windows.exe'
beacon = runpy.run_path(str(root / 'libuxplay/Bluetooth_LE_beacon/uxplay-beacon-windows.py'))

with tempfile.TemporaryDirectory() as temp:
    status = Path(temp) / 'trạng thái.ble'
    config = Path(temp) / 'empty.rc'
    config.touch()
    env = dict(os.environ, UXPLAYRC=str(config), GST_REGISTRY_1_0=str(Path(temp) / 'registry.bin'))
    command = [exe, '--uxplay-engine']
    with subprocess.Popen(command, stdin=subprocess.PIPE, env=env) as engine:
        try:
            args = ['-n', 'BLE test', '-nh', '-m', '-vs', '0', '-a', '-ble', str(status)]
            engine.stdin.write(json.dumps(args).encode() + b'\n')
            engine.stdin.flush()
            deadline = time.monotonic() + 15
            while engine.poll() is None and time.monotonic() < deadline:
                port, pid = beacon['read_ble_file'](status)
                if port and pid == engine.pid:
                    break
                time.sleep(0.05)
            else:
                raise AssertionError('Beacon did not recognize the live engine')
            engine.stdin.close()
            assert engine.wait(timeout=10) == 0
            assert not status.exists(), 'Engine did not clean up the BLE file'
        finally:
            if engine.poll() is None:
                engine.kill()

    invalid = subprocess.run(command, input=b'["-n"]\n', env=env, timeout=10)
    assert invalid.returncode == 1, 'Invalid engine arguments must report failure'
