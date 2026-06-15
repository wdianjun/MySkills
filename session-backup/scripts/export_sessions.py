import json, os, re, glob

WORKSPACE = os.path.expanduser("~/Documents/test_chat")
CODEX_HOME = os.path.expanduser("~/.codex")

def first_user_msg(sp):
    with open(sp) as f:
        for line in f:
            try:
                d = json.loads(line)
                if d.get("type") == "event_msg" and d.get("payload", {}).get("type") == "user_message":
                    return d["payload"]["message"].strip()
            except: pass
    return "无标题"

def export_session(sp):
    fname = os.path.basename(sp).replace(".jsonl", "")
    date_match = re.search(r'(\d{4}-\d{2}-\d{2})', fname)
    date_str = date_match.group(1) if date_match else "unknown"
    title = first_user_msg(sp)[:50].replace("\n", " ")
    safe_title = re.sub(r'[^\w\u4e00-\u9fff\s]', '', title).strip()[:25]
    out_name = f"会话记录_{date_str}_{safe_title}.md"
    out_path = os.path.join(WORKSPACE, out_name)
    msgs = []
    with open(sp) as f:
        for line in f:
            try:
                d = json.loads(line)
                t = d.get("type",""); p = d.get("payload",{})
                if t == "event_msg" and p.get("type") in ("user_message","agent_message"):
                    msgs.append((p["type"], p.get("message","").strip()))
            except: pass
    lines = [f"# 会话记录 — {date_str}\n\n", f"**标题**: {title}\n\n", "---\n\n"]
    turn, i = 1, 0
    while i < len(msgs):
        tp, msg = msgs[i]
        if tp == "user_message":
            lines.append(f"## 第 {turn} 轮\n\n**👤 用户**:\n\n{msg}\n\n")
            i += 1
            while i < len(msgs) and msgs[i][0] == "agent_message":
                lines.append(f"**🤖 Codex**:\n\n{msgs[i][1]}\n\n")
                i += 1
            lines.append("---\n\n")
            turn += 1
        else: i += 1
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("".join(lines))
    return out_name, turn - 1

def main():
    files = glob.glob(os.path.join(CODEX_HOME, "sessions/**/*.jsonl"), recursive=True)
    files += glob.glob(os.path.join(CODEX_HOME, "archived_sessions/*.jsonl"))
    for sp in files:
        name, turns = export_session(sp)
        print(f"  {name} ({turns} rounds)")
    print("DONE")

if __name__ == "__main__":
    main()
