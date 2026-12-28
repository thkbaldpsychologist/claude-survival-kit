import argparse
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path, nargs="?", help="Omit to generate or resume ten questions")
parser.add_argument("output", type=Path, nargs="?")
args = parser.parse_args()
print("WARNING: Automated use may get your Claude account suspended or banned. Questions go to Claude and usage may cost money.", file=sys.stderr)
auto = args.source is None
source = args.source or Path("claude-questions.txt")
output = args.output or (Path("claude-answers.jsonl") if auto else source.with_name(source.name + ".answers.jsonl"))
if output.resolve() == source.resolve() or output.is_symlink() or (auto and source.is_symlink()):
    raise SystemExit("Choose separate regular files.")
if auto and not source.exists() and output.exists() and output.stat().st_size:
    raise SystemExit("Missing saved questions. Restore them or use a new directory.")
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
        def ask(prompt, spec, instruction):
            result = run("-p", "--output-format", "json", "--tools", "", "--strict-mcp-config",
                         "--no-session-persistence", "--setting-sources", "project", "--json-schema", spec,
                         "--system-prompt", instruction, data=prompt)
            if result.returncode:
                raise SystemExit("Claude stopped. Check login and usage limits. Resume with the same arguments.")
            envelope = json.loads(result.stdout)
            response = envelope.get("structured_output")
            if envelope.get("is_error") or envelope.get("subtype") != "success" or not isinstance(response, dict):
                raise SystemExit("Claude returned no usable structured response. Stopping.")
            return response

        generate = auto and not source.exists()
        if not generate:
            prompts = list(dict.fromkeys(s.strip() for s in source.read_text(encoding="utf8").splitlines() if s.strip()))
            if not prompts:
                raise SystemExit("No prompts found.")
        if generate or any(p not in done for p in prompts):
            status = run("auth", "status", "--json")
            auth = json.loads(status.stdout) if not status.returncode else {}
            if not (auth.get("loggedIn") and auth.get("apiProvider") == "firstParty"
                    and auth.get("authMethod") in ("oauth_token", "claude.ai", "oauth")
                    and not auth.get("apiKeySource")):
                raise SystemExit("Claude plan login required. Check claude auth status.")
        if generate:
            spec = {"type": "object", "additionalProperties": False, "required": ["questions"],
                    "properties": {"questions": {"type": "array", "items": {"type": "string"}}}}
            items = ask("Write ten distinct one-line questions across cooking, language, everyday physics, "
                        "gardening and geography. Mix difficulty levels. Use no personal data.",
                        json.dumps(spec), "Create self-contained educational questions only.").get("questions")
            if not isinstance(items, list) or len(items) != 10 or not all(
                    isinstance(q, str) and q.strip() and len(q.splitlines()) == 1 for q in items):
                raise SystemExit("Invalid question batch. Nothing sent for answering.")
            prompts = [q.strip() for q in items]
            if len(set(prompts)) != 10:
                raise SystemExit("Duplicate questions. Nothing sent for answering.")
            with source.open("x", encoding="utf8") as queue:
                queue.write("\n".join(prompts) + "\n")
            print(f"Saved questions to {source}", flush=True)
        todo = [p for p in prompts if p not in done]
        for i, prompt in enumerate(todo, 1):
            response = ask(prompt, schema, "Give a direct answer and a brief reader-facing explanation "
                           "with supporting facts or a check. Omit private deliberation.")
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
