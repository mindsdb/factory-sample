# factory-sample

A small repository for a first run of the Engineering Factory in Cowork. Its one function, `slugify` in `sample.py`, has a bug, and `test_sample.py` fails until the bug is fixed.

Factory's "Try it" card clones this repository into `~/factory-sample`, makes a sample project on it, and fills the Start box with this small fix:

> Fix slugify in sample.py so that python3 -m unittest passes.

## Run the test

The test needs Python 3.9 or later and nothing else:

```sh
python3 -m unittest
```

Before the fix, it reports `FAILED (failures=2)`. After the fix, it reports `OK`.

## What a run changes

A run writes its fix on a branch in your clone. You can't push to this repository, so when an agent asks to push a branch or open a pull request, decline it. The fix stays on its branch in `~/factory-sample`.
