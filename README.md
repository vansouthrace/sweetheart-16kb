# Sweetheart 16KB

A tiny Python companion that answers one conversation turn: it uses your name and mood, recalls people and places from earlier turns, and never repeats its last reply.

[![make.fun · u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/vansouthrace/sweetheart-16kb/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/vansouthrace/sweetheart-16kb/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

## How it works

`main.py` (stdlib only) reads the case JSON line from `/input/<id>.in` and writes one JSON line `{"reply": ..., "remember": [...]}` to `/output/<id>.out`. It finds every earlier user line the new message brings up (a shared word of 3+ characters), names everyone from those lines in its reply, picks one word from the given mood's list, and files every name in the message into `remember` so later turns can recall it. The reply is built from a short fixed template, so it never repeats the companion's previous line word for word. When many names are recalled, the template shortens itself to stay inside the 400-character reply limit.

## Testing

Run the entry on each public case and check the answer with the kit checker:

```sh
node examples/reference/checker/main.ts <input> <any-file> <answer>
```

All ten public cases pass, the output is byte-identical across repeated runs, and each case runs in well under the 1.2 s cap.
