"""Run with Windows beacon Python against a staged AirPlay-Windows.exe."""

import json
import os
from pathlib import Path
import plistlib
import runpy
import socket
import struct
import subprocess
import sys
import tempfile
import time

root = Path(__file__).resolve().parents[1]
exe = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / 'release/AirPlay-Windows.exe'
beacon = runpy.run_path(str(root / 'libuxplay/Bluetooth_LE_beacon/uxplay-beacon-windows.py'))


def receiver_info(port):
    with socket.create_connection(('127.0.0.1', port), timeout=3) as sock, sock.makefile('rb') as response:
        sock.sendall(b'GET /info?txtAirPlay?txtRAOP RTSP/1.0\r\n\r\n')
        assert response.readline().startswith(b'RTSP/1.0 200')
        headers = {}
        while (line := response.readline()) != b'\r\n':
            assert line, 'Engine closed the connection before sending headers'
            key, value = line.split(b':', 1)
            headers[key] = value
        info = plistlib.loads(response.read(int(headers[b'Content-Length'])))
        assert b'deviceid=' + info['deviceID'].encode() in info['txtAirPlay']
        assert b'txtvers=' in info['txtRAOP']
        return info


def run_engine(args):
    with subprocess.Popen(command, stdin=subprocess.PIPE, env=env) as engine:
        try:
            engine.stdin.write(json.dumps(args).encode() + b'\n')
            engine.stdin.flush()
            deadline = time.monotonic() + 15
            while engine.poll() is None and time.monotonic() < deadline:
                port, pid = beacon['read_ble_file'](status)
                if port and pid == engine.pid:
                    break
                time.sleep(0.05)
            else:
                raise AssertionError(f'No live BLE status for {args}, exit={engine.poll()}')
            info = receiver_info(port)
            engine.stdin.close()
            assert engine.wait(timeout=10) == 0
            assert not status.exists(), 'Engine did not clean up the BLE file'
            return info
        finally:
            if engine.poll() is None:
                engine.kill()


def rejected(args):
    result = subprocess.run(command, input=json.dumps(args).encode() + b'\n', env=env,
                            capture_output=True, timeout=10)
    assert result.returncode == 1, (args, result.returncode, result.stderr)
    assert not status.exists(), 'A failed engine published BLE status'
    return result.stdout + result.stderr


with tempfile.TemporaryDirectory() as temp:
    status = Path(temp) / 'trạng thái.ble'
    config = Path(temp) / 'cấu hình.rc'
    config.write_bytes(b'n "BLE test"\r\nnh\r\n')
    env = dict(os.environ, UXPLAYRC=str(config), GST_REGISTRY_1_0=str(Path(temp) / 'registry.bin'),
               USERPROFILE=temp)
    for key in ('HOME', 'XDG_CONFIG_HOMEDIR', 'LANGUAGE', 'LANG', 'LC_ALL', 'LC_MESSAGES'):
        env.pop(key, None)
    command = [exe, '--uxplay-engine']
    args = ['-m', '-a', '-ble', str(status)]
    header = struct.pack('<HI', 7000, os.getpid())
    name = Path(sys.executable).name.encode()
    for data in (header[:5], header, header + name[:-1], b'\0\0' + header[2:] + name):
        status.write_bytes(data)
        assert beacon['read_ble_file'](status) == (None, None)
    status.write_bytes(header + name.upper() + b'\0')
    assert beacon['read_ble_file'](status) == (7000, os.getpid())
    status.unlink()

    audio = run_engine(args + ['-vs', '0', '-hls', '-ca'])
    assert audio['name'] == 'BLE test' and not audio['features'] & 0x11
    for language in ([], ['-lang', 'vi']):
        video = run_engine(args + ['-rc', str(config), '-vs', 'fakesink', '-hls'] + language)
        assert video['name'] == 'BLE test' and video['features'] & 0x11 == 0x11

    for option in ('-v', '-h'):
        result = subprocess.run(command, input=json.dumps(['-dacp', option]).encode() + b'\n',
                                env=env, capture_output=True, timeout=10, check=True)
        assert b'\x1eUXPLAY_READY' not in result.stderr
    rejected(['-n'])
    rejected(['-rc', str(Path(temp) / 'missing.rc')])
    assert b'zQ7' not in rejected(['-pw', 'zQ7'])
    with socket.socket() as occupied:
        occupied.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        occupied.bind(('0.0.0.0', 0))
        occupied.listen()
        port = occupied.getsockname()[1]
        output = rejected(args + ['-vs', '0', '-p', 'tcp', f'1024,{port},1025'])
        assert b'Cannot start RAOP listener' in output, output
    for data in (b'n \xff', b'n "unfinished'):
        config.write_bytes(data)
        rejected(['-rc', str(config), '-v'])

    subprocess.run([sys.executable, root / 'libuxplay/Bluetooth_LE_beacon/uxplay-beacon-windows.py',
                    '--watch-stdin', '--path', status, '--interval', '30', '--ipv4', '127.0.0.1'],
                   input=b'', timeout=5, check=True)
