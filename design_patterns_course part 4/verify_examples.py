"""Runs every on-screen code sample and compares its output with what the video shows."""
import os
import subprocess
import sys
import tempfile

import code_samples as cs


def run_python(name, src, expected):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "prog.py")
        with open(p, "w", encoding="utf-8") as f:
            f.write(src)
        out = subprocess.run([sys.executable, p], capture_output=True, text=True)
    got = out.stdout.strip()
    ok = out.returncode == 0 and got == expected.strip()
    print(("PASS " if ok else "FAIL ") + "python " + name)
    if not ok:
        print(out.stderr or got)
    return ok


def run_java(name, body, usage, expected):
    imports = "import java.util.ArrayList;\nimport java.util.List;\n"
    body = body.replace(imports, "")
    main = "public class Main {\n    public static void main(String[] args) {\n"
    main += "\n".join("        " + ln for ln in usage.strip().splitlines())
    main += "\n    }\n}\n"
    src = imports + body + "\n" + main
    with tempfile.TemporaryDirectory() as d:
        with open(os.path.join(d, "Main.java"), "w", encoding="utf-8") as f:
            f.write(src)
        c = subprocess.run(["javac", "Main.java"], cwd=d, capture_output=True, text=True)
        if c.returncode != 0:
            print("FAIL java " + name + " (compile)")
            print(c.stderr)
            return False
        r = subprocess.run(["java", "Main"], cwd=d, capture_output=True, text=True)
    ok = r.stdout.strip() == expected.strip()
    print(("PASS " if ok else "FAIL ") + "java   " + name)
    if not ok:
        print(r.stdout, r.stderr)
    return ok


def main():
    j = "\n"
    results = [
        run_python("observer", cs.OBS_PY_STATION + j + cs.OBS_PY_DISPLAYS + j + cs.OBS_PY_USAGE, cs.OBS_PY_OUTPUT),
        run_python("strategy", cs.STR_PY_STRATEGIES + j + cs.STR_PY_APP + j + cs.STR_PY_USAGE, cs.STR_PY_OUTPUT),
        run_python("command", cs.CMD_PY_LIGHT + j + cs.CMD_PY_COMMANDS + j + cs.CMD_PY_REMOTE + j + cs.CMD_PY_USAGE, cs.CMD_PY_OUTPUT),
        run_python("command undo", cs.CMD_PY_LIGHT + j + cs.CMD_PY_UNDO_CMD + j + cs.CMD_PY_UNDO_REMOTE + j + cs.CMD_PY_UNDO_USAGE, cs.CMD_PY_UNDO_OUTPUT),
        run_java("observer", cs.OBS_JAVA_IFACE + cs.OBS_JAVA_DISPLAYS + cs.OBS_JAVA_STATION_A + cs.OBS_JAVA_STATION_B, cs.OBS_JAVA_USAGE, cs.OBS_PY_OUTPUT),
        run_java("strategy", cs.STR_JAVA_STRATEGIES + cs.STR_JAVA_APP, cs.STR_JAVA_USAGE, cs.STR_PY_OUTPUT),
        run_java("command", cs.CMD_JAVA_IFACE + cs.CMD_JAVA_ON + cs.CMD_JAVA_OFF + cs.CMD_JAVA_REMOTE, cs.CMD_JAVA_USAGE, cs.CMD_PY_OUTPUT),
    ]
    print("ALL PASSED" if all(results) else "SOME FAILED")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
