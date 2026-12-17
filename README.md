# The Funniest 2030 Prediction in One Line

![make.fun](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.svg)
![rank](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/shubings/makefun-prediction-2030-20261217/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/shubings/makefun-prediction-2030-20261217/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)

A deterministic, standard-library-only program that writes one funny,
believable, wholesome prediction about 2030 in a single line (at most
160 characters): the fridge judges the snacks, the car gossips with the
toaster, and the human still hits snooze on an alarm clock with a PhD.

## Run

```bash
python3 main.py
```

Writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set, otherwise to `/output/entry.txt`, falling
back to `./entry.txt` if neither location is writable. No network, no
dependencies, same output on every run.
