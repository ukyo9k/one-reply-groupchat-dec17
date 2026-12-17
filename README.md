# One Reply: Group-Chat Argument Ender

![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)
![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/ukyo9k/one-reply-groupchat-dec17/rank.svg)
![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/ukyo9k/one-reply-groupchat-dec17/reward.svg)

Entry for the make.fun bounty
[The One Reply That Ends Any Group-Chat Argument](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26).

A tiny Python program (standard library only, no network) that writes one
deadpan message of 25 words or fewer to `/output/entry.txt` — a mock-official
pause that ends a heated group chat by making the next person to type
personally responsible for performing the whole thread for grandma.
Deterministic: the same bytes on every run.

## Run

```sh
python3 main.py
cat /output/entry.txt   # falls back to ./output/entry.txt if /output is not writable
```

## License

MIT — see [LICENSE](LICENSE).
