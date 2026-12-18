#!/usr/bin/env bash
# 把 my-writing-style 软链接到各个 agent 的 skill 目录。
# 所有 agent 读写的都是仓库里这一份，任何一个 agent 改了修改记录，其他 agent 马上能读到。
set -euo pipefail

# 取这个文件夹的真实路径（就算是通过软链接运行，也不会链接到自己）
SRC="$(cd "$(dirname "$0")" && pwd -P)"
NAME="$(basename "$SRC")"

link() {
  local dir="$1"
  local target="$dir/$NAME"
  mkdir -p "$dir"
  if [ -L "$target" ]; then
    ln -sfn "$SRC" "$target"
    echo "已更新：$target"
  elif [ -e "$target" ]; then
    echo "跳过：$target 已经存在，而且不是软链接。先把它挪走再运行一次。"
  else
    ln -s "$SRC" "$target"
    echo "已链接：$target"
  fi
}

link "$HOME/.claude/skills"   # Claude Code（Cursor、OpenCode 也会读这里）
link "$HOME/.agents/skills"   # Codex、Cursor、Gemini CLI、OpenCode 等共用的目录

# 某个 agent 没识别到这个 skill 时，取消对应一行的注释，再运行一次：
# link "$HOME/.codex/skills"
# link "$HOME/.gemini/skills"
# link "$HOME/.cursor/skills"
