"""config.toml의 내용을 디스코드 활동 상태로 표시한다. (Windows, Python 3.11+)"""
import json
import os
import shutil
import struct
import sys
import time
import tomllib
import uuid
from pathlib import Path

# exe로 실행하면 설정 파일은 exe 옆에, 기본 설정은 exe 안에 있다.
FROZEN = getattr(sys, "frozen", False)
CONFIG = Path(sys.executable if FROZEN else __file__).resolve().with_name("config.toml")
EXAMPLE = Path(__file__).resolve().with_name("config.example.toml")
POLL_SECONDS = 2
REFRESH_SECONDS = 15  # 주기적으로 다시 보내서 디스코드가 꺼졌는지 확인
RETRY_SECONDS = 10

OP_HANDSHAKE, OP_FRAME, OP_CLOSE, OP_PING, OP_PONG = range(5)


class ConfigError(Exception):
    pass


class DiscordError(Exception):
    """디스코드가 요청을 거부함."""


def load_config():
    try:
        # 메모장이 BOM을 붙여 저장해도 읽히도록 utf-8-sig 사용
        cfg = tomllib.loads(CONFIG.read_text(encoding="utf-8-sig"))
    except OSError as e:
        raise ConfigError(f"config.toml을 읽을 수 없습니다: {e}")
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
        raise ConfigError(f"config.toml 형식이 잘못됐습니다: {e}")

    cfg["client_id"] = str(cfg.get("client_id", "")).strip()
    if not (cfg["client_id"].isascii() and cfg["client_id"].isdigit()):
        raise ConfigError("client_id에 Application ID(숫자)를 넣어 주세요.")
    if not str(cfg.get("name", "")).strip():
        raise ConfigError("name에 게임 이름을 넣어 주세요.")
    for key in ("name", "details", "state", "large_text", "small_text"):
        value = str(cfg.get(key, "")).strip()
        if value and not 2 <= len(value) <= 128:
            raise ConfigError(f"{key}은(는) 2~128자여야 합니다.")
        cfg[key] = value
    buttons = cfg.get("buttons", [])
    if not isinstance(buttons, list) or len(buttons) > 2:
        raise ConfigError("버튼은 [[buttons]] 형식으로 최대 2개까지 넣을 수 있습니다.")
    for b in buttons:
        if not isinstance(b, dict) or not b.get("label") or not b.get("url"):
            raise ConfigError("버튼에는 label과 url이 모두 필요합니다.")
    return cfg


def build_activity(cfg, started):
    activity = {"type": 0, "name": cfg["name"]}
    for key in ("details", "state"):
        if cfg[key]:
            activity[key] = cfg[key]
    if cfg.get("show_elapsed", True):
        activity["timestamps"] = {"start": int(started * 1000)}
    assets = {k: cfg[k] for k in ("large_image", "large_text", "small_image", "small_text")
              if cfg.get(k)}
    if assets:
        activity["assets"] = assets
    if cfg.get("buttons"):
        activity["buttons"] = [{"label": b["label"], "url": b["url"]} for b in cfg["buttons"]]
    return activity


class Discord:
    """디스코드 앱과 로컬 파이프로 통신한다."""

    def __init__(self, client_id):
        for i in range(10):
            try:
                self.pipe = open(rf"\\.\pipe\discord-ipc-{i}", "r+b", buffering=0)
                break
            except OSError:
                continue
        else:
            raise ConnectionError("디스코드 앱을 찾을 수 없습니다.")
        try:
            self._send(OP_HANDSHAKE, {"v": 1, "client_id": client_id})
            self._receive()
        except BaseException:
            self.close()
            raise

    def _send(self, op, payload):
        data = json.dumps(payload).encode()
        self.pipe.write(struct.pack("<II", op, len(data)) + data)

    def _read(self, size):
        data = b""
        while len(data) < size:
            chunk = self.pipe.read(size - len(data))
            if not chunk:
                raise ConnectionError("디스코드와 연결이 끊어졌습니다.")
            data += chunk
        return data

    def _receive(self):
        while True:
            op, size = struct.unpack("<II", self._read(8))
            payload = json.loads(self._read(size))
            if op == OP_PING:
                self._send(OP_PONG, payload)
            elif op == OP_CLOSE:
                raise DiscordError(payload.get("message", payload))
            else:
                return payload

    def set_activity(self, activity):
        nonce = str(uuid.uuid4())
        self._send(OP_FRAME, {"cmd": "SET_ACTIVITY", "nonce": nonce,
                              "args": {"pid": os.getpid(), "activity": activity}})
        while True:
            reply = self._receive()
            if reply.get("nonce") == nonce:
                break
        if reply.get("evt") == "ERROR":
            raise DiscordError(reply["data"].get("message", reply["data"]))
        return reply.get("data")

    def close(self):
        self.pipe.close()


def log(message):
    print(time.strftime("[%H:%M:%S]"), message, flush=True)


def config_mtime():
    try:
        return CONFIG.stat().st_mtime_ns
    except OSError:
        return None


def wait_for_change(mtime, seconds=None):
    """설정 파일이 바뀌거나 seconds가 지날 때까지 기다린다."""
    end = None if seconds is None else time.monotonic() + seconds
    while config_mtime() == mtime and (end is None or time.monotonic() < end):
        time.sleep(POLL_SECONDS)


def main():
    started = time.time()
    discord = connected_id = shown = None
    log("시작했습니다. 끄려면 Ctrl+C를 누르거나 창을 닫으세요.")
    if not CONFIG.exists():
        try:
            shutil.copyfile(EXAMPLE, CONFIG)
            log(f"설정 파일을 만들었습니다: {CONFIG}")
        except OSError as e:
            log(f"설정 파일을 만들지 못했습니다: {e}")
    try:
        while True:
            mtime = config_mtime()
            try:
                cfg = load_config()
                if discord and connected_id != cfg["client_id"]:
                    discord.close()
                    discord = None
                if discord is None:
                    discord = Discord(cfg["client_id"])
                    connected_id, shown = cfg["client_id"], None
                activity = build_activity(cfg, started)
                discord.set_activity(activity)
                if activity != shown:
                    log(f"표시 중: {cfg['name']}")
                    shown = activity
                wait_for_change(mtime, REFRESH_SECONDS)
            except ConfigError as e:
                log(f"설정 오류: {e} 고쳐서 저장하면 다시 시도합니다.")
                wait_for_change(mtime)
            except DiscordError as e:
                log(f"디스코드가 거부했습니다: {e} / config.toml을 고쳐서 저장하면 다시 시도합니다.")
                if discord:
                    discord.close()
                    discord = None
                wait_for_change(mtime)
            except OSError as e:
                log(f"{e} {RETRY_SECONDS}초 후 다시 연결합니다.")
                if discord:
                    discord.close()
                    discord = None
                wait_for_change(mtime, RETRY_SECONDS)
    except KeyboardInterrupt:
        log("종료합니다.")
    finally:
        if discord:
            discord.close()


if __name__ == "__main__":
    if sys.platform != "win32":
        sys.exit("Windows 전용 프로그램입니다.")
    main()
