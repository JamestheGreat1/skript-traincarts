"""Boot an isolated Paper server and verify addon startup and Skript parsing.

Only for disposable CI test directories. Does not exercise moving trains.
"""
import pathlib
import re
import subprocess
import sys
import time


def make_script():
    lines = [
        'on load:',
        '    send "[STC-SMOKE] Syntax loaded" to console',
        '',
        'on traincarts sign trigger:',
        '    set {_train} to event-train',
        '    set {_cart} to event-cart',
        '    set {_passengers::*} to event-passengers',
        '    set {_trigger} to event-trigger',
        '    set {_data} to event-data',
        '    set {_action} to event-action',
        '    set {_sign} to event-sign',
        '    set {_rail} to event-rail',
        '    set {_type} to event-sign-type',
        '    set {_location} to traincarts sign location',
        '    set {_line} to line 4 of traincarts sign',
        '    if event-sign is powered:',
        '        set {_powered} to true',
        '    if event-train is empty:',
        '        set {_empty} to true',
        '    if event-train has passengers:',
        '        set {_occupied} to true',
        '    if event-train contains passengers:',
        '        set {_occupied} to true',
        '',
        'on tc sign trigger "compat-launch-never-dispatch":',
    ]
    for direction in ("", " forward", " backward", " north", " east", " south", " west"):
        for unit in ("", " bpt", " bps", " m/s", " mph", " kph", " km/h"):
            for duration in ("", " over 10 blocks", " over 2 seconds"):
                lines.append(f"    launch event-train{direction} at 1{unit}{duration}")
    lines += [
        '    stop event-train',
        '    reverse event-train',
        '    eject event-passengers',
        '    destroy event-train',
    ]
    return "\n".join(lines) + "\n"


def main():
    root = pathlib.Path(sys.argv[1]).resolve()
    script = root / "plugins" / "Skript" / "scripts" / "compat-smoke.sk"
    script.parent.mkdir(parents=True, exist_ok=True)
    script.write_text(make_script(), encoding="utf-8")
    (root / "eula.txt").write_text("eula=true\n", encoding="utf-8")
    (root / "server.properties").write_text(
        "server-ip=127.0.0.1\nserver-port=25565\nlevel-type=minecraft:flat\n"
        "generate-structures=false\nview-distance=3\nsimulation-distance=3\n"
        "online-mode=true\nmax-players=1\n", encoding="utf-8"
    )
    log = root / "smoke-console.log"

    def read_log():
        raw = log.read_text(encoding="utf-8", errors="replace")
        return re.sub(r"\x1b\[[0-9;]*m|§.", "", raw)

    with log.open("wb") as out:
        proc = subprocess.Popen(
            ["java", "-Xms512M", "-Xmx2G", "-jar", "paper.jar", "nogui"],
            cwd=root, stdin=subprocess.PIPE, stdout=out, stderr=subprocess.STDOUT,
        )
        try:
            deadline = time.monotonic() + 300
            while time.monotonic() < deadline:
                if proc.poll() is not None:
                    raise RuntimeError(f"Paper exited before startup: {proc.returncode}")
                output = read_log()
                if "Done (" in output and "[STC-SMOKE] Syntax loaded" in output:
                    break
                time.sleep(2)
            else:
                raise RuntimeError("Paper startup or Skript load marker timed out")

            output = read_log()
            if f"Enabled (v{sys.argv[2]})" not in output:
                raise RuntimeError("Addon enable marker missing")
            error_patterns = (
                r"Error occurred while enabling skript-traincarts",
                r"Could not load Skript classes",
                r"Could not load.*skript-traincarts",
                r"Disabling skript-traincarts",
                r"NoSuchMethodError|NoClassDefFoundError|UnsupportedClassVersionError",
                r"Encountered [1-9]\d* errors?",
                r"Line \d+:.*compat-smoke\.sk",
                r"Can't understand this (?:condition|effect|expression|event)",
            )
            for pattern in error_patterns:
                if re.search(pattern, output, re.IGNORECASE):
                    raise RuntimeError(f"Unexpected server or parser error: {pattern}")
            print("Paper startup and Skript syntax smoke checks passed (147 launch patterns).")
        finally:
            if proc.poll() is None:
                try:
                    proc.stdin.write(b"stop\n")
                    proc.stdin.flush()
                    proc.wait(timeout=45)
                except (BrokenPipeError, subprocess.TimeoutExpired):
                    proc.kill()
                    proc.wait()
            print(read_log()[-24000:])


if __name__ == "__main__":
    main()
