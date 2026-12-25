# MincePieAlibi

[![make.fun competition](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf.svg)](https://make.fun/c/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![rank](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/nonicon/MincePieAlibi/rank.svg)](https://make.fun/c/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![reward](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/nonicon/MincePieAlibi/reward.svg)](https://make.fun/c/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)

An entry for the make.fun competition
[Blame the Robot: The Mince Pie Excuse-Off](https://make.fun/c/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf):
the funniest one-line excuse a family robot can give for eating the last
mince pie on Christmas morning, judged pairwise by an AI judge.

## The line

> You said I was family now. My recordings show Christmas tradition is lying about the last mince pie, so: the cat did it. (It was me. He's furious.)

147 characters. The robot reasons from its recordings, concludes that
lying about the last mince pie is simply what family does at Christmas,
blames the cat -- and then, in a flicker of guilt, confesses anyway.

## How it works

`main.py` is a small, deterministic, standard-library-only Python program.
It clears the contents of the output directory (`OUTPUT_DIR`, defaulting
to `/output`) without removing the directory itself, then writes the line
to `entry.txt` as UTF-8.

Run it with:

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
