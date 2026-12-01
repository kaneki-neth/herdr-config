#!/usr/bin/env python3
"""Windows-native Antigravity CLI statusLine helper for over9k-usage."""
import json
import os
import re
import sys
import time


def fmt_left(sec):
    s = int(sec or 0)
    if s <= 0:
        return "now"
    if s < 3600:
        return f"{s // 60}m"
    if s < 86400:
        return f"{s // 3600}h {(s % 3600) // 60}m"
    return f"{s // 86400}d {(s % 86400) // 3600}h"


def fmt_pct(pct):
    c = "31" if pct >= 80 else "33" if pct >= 50 else "32"
    return f"\x1b[{c}m{round(pct)}%\x1b[0m"


def dim(text):
    return f"\x1b[2m{text}\x1b[0m"


def newest(new_b, old_b):
    if not isinstance(old_b, dict):
        return new_b
    nt, ot = new_b.get("reset_time") or "", old_b.get("reset_time") or ""
    if nt > ot:
        return new_b
    if nt < ot:
        return old_b
    if (old_b.get("remaining_fraction") if old_b.get("remaining_fraction") is not None else 1) < (
        new_b.get("remaining_fraction") if new_b.get("remaining_fraction") is not None else 1
    ):
        merged = dict(new_b)
        merged["remaining_fraction"] = old_b["remaining_fraction"]
        return merged
    return new_b


def main():
    raw = sys.stdin.read()
    try:
        data = json.loads(raw)
    except Exception:
        return

    quota = data.get("quota")
    if isinstance(quota, dict):
        usage_dir = os.path.join(os.path.expanduser("~"), ".cache", "over9k", "usage")
        os.makedirs(usage_dir, exist_ok=True)
        path = os.path.join(usage_dir, "antigravity.json")
        try:
            with open(path, encoding="utf-8") as f:
                saved = json.load(f)
        except Exception:
            saved = {}
        saved_q = saved.get("quota") if isinstance(saved, dict) and isinstance(saved.get("quota"), dict) else {}
        merged_q = {k: newest(v, saved_q.get(k)) for k, v in quota.items() if isinstance(v, dict)}
        payload = {"at": int(time.time()), "plan": data.get("plan_tier"), "quota": merged_q}
        tmp = f"{path}.{os.getpid()}"
        try:
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(payload, f, separators=(",", ":"))
            os.replace(tmp, path)
        except OSError:
            pass

    # Print optional status line under agy prompt
    parts = []
    ctx = (data.get("context_window") or {}).get("used_percentage")
    if ctx is not None:
        parts.append(f"context {fmt_pct(ctx)}")

    if isinstance(quota, dict):
        dn = (data.get("model") or {}).get("display_name") or ""
        is_gem = bool(re.match(r"^Gemini", dn, re.I))
        mine, other, other_name = ("gemini", "3p", "Claude/GPT") if is_gem else ("3p", "gemini", "Gemini")

        def bucket(prefix, suffix, label):
            b = quota.get(f"{prefix}-{suffix}")
            if not isinstance(b, dict):
                return None
            used = (1.0 - (b.get("remaining_fraction") if b.get("remaining_fraction") is not None else 1.0)) * 100.0
            return f"{label} {fmt_pct(used)} {dim('· ' + fmt_left(b.get('reset_in_seconds')))}"

        for suffix, label in (("5h", "5h"), ("weekly", "week")):
            s = bucket(mine, suffix, label)
            if s:
                parts.append(s)
        other_parts = [s for s in (bucket(other, "5h", "5h"), bucket(other, "weekly", "week")) if s]
        if other_parts:
            parts.append(f"{other_name} " + "   ".join(other_parts))

    if parts:
        sys.stdout.write("   ".join(parts))


if __name__ == "__main__":
    main()
