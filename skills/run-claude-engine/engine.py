import argparse
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path)
parser.add_argument("output", type=Path, nargs="?")
args = parser.parse_args()
print("Questions go to Claude. Usage may cost money and automated use may risk account restrictions.", file=sys.stderr)
source = args.source.resolve()
output = args.output or source.with_name(source.name + ".answers.jsonl")
if output.resolve() == source or output.is_symlink():
    raise SystemExit("Choose a separate output file.")
prompts = list(dict.fromkeys(s.strip() for s in source.read_text(encoding="utf8").splitlines() if s.strip()))
if not prompts:
    raise SystemExit("No prompts found.")
schema = json.dumps({"type": "object", "additionalProperties": False,
                     "properties": {k: {"type": "string", "minLength": 1} for k in ("answer", "explanation")},
                     "required": ["answer", "explanation"]})
if any(os.getenv(k) for k in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_BASE_URL")):
    raise SystemExit("This command expects a Claude plan login without API overrides.")
env = os.environ.copy()
for key in list(env):
    if key.startswith(("ANTHROPIC_", "CLAUDE_CODE_USE_")) or key == "CLAUDECODE":
        del env[key]
with tempfile.TemporaryDirectory() as work:
    def run(*args, data=None):
        return subprocess.run(["claude", *args], input=data, text=True, capture_output=True,
                              env=env, cwd=work, timeout=600)
    os.umask(0o077)
    with output.open("a+", encoding="utf8") as f:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        f.seek(0)
        done = set()
        for line in f:
            row = json.loads(line)
            if not line.endswith("\n") or not all(isinstance(row.get(k), str) and row[k].strip()
                                                   for k in ("prompt", "answer", "explanation")):
                raise SystemExit("Check existing output before resuming.")
            done.add(row["prompt"])
        todo = [p for p in prompts if p not in done]
        if todo:
            status = run("auth", "status", "--json")
            auth = json.loads(status.stdout) if not status.returncode else {}
            if not (auth.get("loggedIn") and auth.get("apiProvider") == "firstParty"
                    and auth.get("authMethod") in ("oauth_token", "claude.ai", "oauth")
                    and not auth.get("apiKeySource")):
                raise SystemExit("Claude plan login required. Check claude auth status.")
        for i, prompt in enumerate(todo, 1):
            result = run("-p", "--output-format", "json", "--tools", "", "--strict-mcp-config",
                         "--no-session-persistence", "--setting-sources", "project", "--json-schema", schema,
                         "--system-prompt", 'Respond only with a JSON object containing two nonempty strings, "answer" and "explanation". Provide a direct answer and a short reader-facing explanation with supporting facts or a check. Omit private deliberation.',
                         data=prompt)
            if result.returncode:
                raise SystemExit("Claude stopped. Check usage limits or login before resuming.")
            envelope = json.loads(result.stdout)
            if envelope.get("is_error") or envelope.get("subtype") != "success":
                raise SystemExit("CLI returned an error. Check quota before resuming.")
            response = envelope.get("structured_output")
            if not isinstance(response, dict):
                raise SystemExit("No structured answer returned. Check the prompt before resuming.")
            record = {"prompt": prompt}
            for key in ("answer", "explanation"):
                value = response.get(key)
                if not isinstance(value, str) or not value.strip():
                    raise SystemExit("Invalid response. Resume to retry this prompt.")
                record[key] = value.strip()
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
            f.flush()
            os.fsync(f.fileno())
            print(f"Saved {i}/{len(todo)} new examples", flush=True)
print(f"Complete. {len(todo)} added to {output}")
