# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/competitions/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/janiyabautista613/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/competitions/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/janiyabautista613/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/competitions/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the [make.fun bounty "One Sentence That Fixes Coding Agents"](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

`main.py` (stdlib only) writes one system-prompt line to `entry.txt`:

> Before calling any API, verify it exists in the installed library or docs; if you cannot verify it, say so and do not use it.

The line targets the most common coding-agent failure mode in production work: inventing an API, flag, or function that does not exist and building on it. It names the exact behavior wanted, closes the verification loop the agent would otherwise skip, and is short enough to paste into a system prompt or `CLAUDE.md` unchanged.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

License: MIT — see [LICENSE](LICENSE).
