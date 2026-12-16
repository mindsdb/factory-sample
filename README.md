# factory-sample

A small repository for a first run of the Engineering Factory in Cowork. Some of its tests fail on purpose, so an agent has something real to fix.

Factory's "Try it" card clones this repository into `~/factory-sample`, makes a sample project on it, and fills the Start box with the first example below. Once the sample project is picked, the Start box offers all five.

## The examples

| Example | Kind of work | What the Start box says | What it works on |
|---|---|---|---|
| Fix a small bug | Small fix | Fix slugify in sample.py so that python3 -m unittest passes. | `sample.py` |
| Add a feature | Feature | Add a search command to notes.py that lists the notes holding a word, in upper or lower case. | `notes.py` |
| Ask a question | General | What does slugify in sample.py do with accented letters, such as the é in Café? Show the line that decides it. | `sample.py` |
| Review a pull request | PR review | Review https://github.com/mindsdb/factory-sample/pull/3, which adds a delete command to notes.py. | [Pull request 3](https://github.com/mindsdb/factory-sample/pull/3) |
| Debug a failing test | Debug | python3 -m unittest discover reading_time fails. Find the cause and fix it. | `reading_time/` |

## Run the tests

The tests need Python 3.9 or later and nothing else. On `main`, both commands fail on purpose:

| Command | On `main` | After the fix |
|---|---|---|
| `python3 -m unittest` | `FAILED (failures=2)`, both in `test_sample.py` | `OK`, after the small fix |
| `python3 -m unittest discover reading_time` | `FAILED (failures=1)` | `OK`, after the debug example |

The first command doesn't search `reading_time/`, so each example has its own failing test.

## What a run changes

A run writes its change on a branch in your clone, in `~/factory-sample`. An agent may then ask to push the branch, open a pull request, or post a comment:

- If you can't push to this repository, answer "Not now". The change stays on its branch in your clone.
- If you are a MindsDB member, you can allow a draft pull request. Close it and delete its branch when you are done, since every new clone brings the branches along.

## Keep the examples working

- Don't merge a fix for `slugify` or `reading_time/` into `main`. The failing tests are the examples.
- Keep [pull request 3](https://github.com/mindsdb/factory-sample/pull/3) open, and don't fix it. Its mistakes are what the reviewer should find.
