# factory-sample

A small repository for a first run of the Engineering Factory in Cowork. Some of its tests fail on purpose, so an agent has something real to fix.

New to Factory? Start with the [getting-started guide](https://github.com/mindsdb/cowork/blob/factory-m0/docs/factory/getting-started.md). It takes you from installing the app to a finished first task on this repository.

Factory's **Try it** card clones this repository into `~/factory-sample`, makes a sample project on it, and fills the Start box with the first example below. Once the sample project exists, the Start page lists the first five examples under **Starter examples**, whatever project the Start box has picked, and each one moves the box to the sample project. The other five start from a Linear issue, the Library and the Coordinator page.

## The examples

| Example | Kind of work | Where it starts | What it works on |
|---|---|---|---|
| [Fix a small bug](#fix-a-small-bug) | Small fix | Start page | `sample.py` |
| [Add a feature](#add-a-feature) | Feature | Start page | `notes.py` |
| [Ask a question](#ask-a-question) | General | Start page | `sample.py` |
| [Review a pull request](#review-a-pull-request) | PR review | Start page | [Pull request 3](https://github.com/mindsdb/factory-sample/pull/3) |
| [Debug a failing test](#debug-a-failing-test) | Debug | Start page | `reading_time/` |
| [Leave a note in the Library](#leave-a-note-in-the-library) | A note on a page | Library | The answer page from [Ask a question](#ask-a-question) |
| [Ask the coordinator](#ask-the-coordinator) | Coordinator | Coordinator page | The project's work items |
| [Pass a message to a running agent](#pass-a-message-to-a-running-agent) | Coordinator | Coordinator page | `test_sample.py`, through Build |
| [Run two work items with one coordinator](#run-two-work-items-with-one-coordinator) | Coordinator, with two work items | Start page, then Coordinator page | `sample.py` and `notes.py` |
| [Start from a Linear issue](#start-from-a-linear-issue) | Small fix | Start box, with a Linear link | `sample.py` |

Each example below has the same parts: what to type, what it works on, what you see, and how you know it worked. To add one, see [Add an example](#add-an-example).

### Fix a small bug

- **Kind of work:** Small fix.
- **Type:** `Fix slugify in sample.py so that python3 -m unittest passes.`
- **Works on:** `sample.py`, with its tests in `test_sample.py`.
- **What you see:** The coordinator prepares the work item and suggests the agent, model and effort. Click **Start work**, and Plan drafts the fix. Sign off on Plan's draft, click **Start** on **Start Build?**, and approve Build's plan. Build fixes `slugify`, runs the tests, and asks for your sign-off. After the sign-off, it asks to open a draft pull request.
- **It worked when:** `python3 -m unittest` prints `OK` on the work item's branch, where it printed `FAILED (failures=2)` on `main`.

### Add a feature

- **Kind of work:** Feature.
- **Type:** `Add a search command to notes.py that lists the notes holding a word, whatever its case.`
- **Works on:** `notes.py`, with its tests in `test_notes.py`.
- **What you see:** The coordinator prepares the work item. Click **Start work**, and Plan drafts the feature and asks for your sign-off. Click **Start** on **Start Build?**. Build shows its plan for your approval, may ask to run commands, and asks for its own sign-off. Last, it asks to open a draft pull request.
- **It worked when:** `python3 notes.py search Room` lists a note that holds "room" in any case, and the work item's branch adds a test for it.

### Ask a question

- **Kind of work:** General.
- **Type:** `What does slugify in sample.py do with accented letters, such as the é in Café? Show the line that decides it.`
- **Works on:** `sample.py`. Nothing changes in the repository.
- **What you see:** The coordinator prepares the work item. Click **Start work**, and Plan scopes the question and asks for your sign-off. Then the Answer agent reads `sample.py` and answers on a page in the Library. It quotes the line that drops the letter and shows what `Café` becomes.
- **It worked when:** The answer names a line of `sample.py`, and that line is the one that decides it.

### Review a pull request

- **Kind of work:** PR review.
- **Type:** `Review https://github.com/mindsdb/factory-sample/pull/3, which adds a delete command to notes.py.`
- **Works on:** [Pull request 3](https://github.com/mindsdb/factory-sample/pull/3). The agent reads it and changes nothing.
- **What you see:** A review page in the Library, with each finding and the line it's about. The agent posts nothing on GitHub.
- **It worked when:** The review finds the two mistakes the pull request holds on purpose. Their answer is in no file here, so the review can't copy it.

### Debug a failing test

- **Kind of work:** Debug.
- **Type:** `python3 -m unittest discover reading_time fails. Find the cause and fix it.`
- **Works on:** `reading_time/`.
- **What you see:** The coordinator prepares the work item. Click **Start work**, and Plan drafts the approach and asks for your sign-off. Click **Start** on **Start Debug?**, and approve Debug's plan. Debug runs the failing test, states the cause, and fixes it. It then asks for your sign-off and to open a draft pull request.
- **It worked when:** `python3 -m unittest discover reading_time` prints `OK` on the work item's branch, where it printed `FAILED (failures=1)` on `main`.

### Leave a note in the Library

- **Kind of work:** None. A note goes to the agent that wrote the page.
- **Do:** Run [Ask a question](#ask-a-question) first. In the Library, open its answer page, and select the line of code it quotes. Click **Note**, type `Which test covers this line?`, and click **Add note**.
- **Works on:** The answer page. Nothing changes in the repository.
- **What you see:** The note shows in the page's tray. Click **Send to Answer**, and the agent answers it on the same page. If the agent has ended, your notes go to the coordinator, or Cowork reopens the agent once you approve it.
- **It worked when:** The page holds the agent's answer, and it names a test in `test_sample.py` or says that none covers the line.

### Ask the coordinator

- **Kind of work:** None. The coordinator is the project's own agent, which keeps its work items in order.
- **Type,** on the Coordinator page: `What's open in this project, and what waits on me?`
- **Works on:** The project's work items, its Inbox and its State page. Nothing changes in the repository.
- **What you see:** The coordinator lists each open work item with its step, and each question or sign-off that waits on you.
- **It worked when:** Each item in its list is one you see in the Inbox or on the Agents page.

### Pass a message to a running agent

- **Kind of work:** None. Agents send each other messages, and you reach one through the coordinator.
- **Do:** Start [Fix a small bug](#fix-a-small-bug). While Build runs, type this on the Coordinator page, in **Ask the coordinator**: `Tell Build to also add a test that slugify("  Hello   World  ") returns "hello-world", and to tell you when it passes.`
- **Works on:** `test_sample.py`, through Build.
- **What you see:** The coordinator messages Build. Build's page lists the message under its **Messages** tab, where you can read every message between Build and the other agents. When Build answers, the coordinator posts the answer in its Chat.
- **It worked when:** The work item's branch adds the test, and the coordinator's Chat says that it passes.

### Run two work items with one coordinator

- **Kind of work:** None of its own. Two work items run side by side, and the project's one coordinator talks to the agents of both.
- **Do:** Start [Fix a small bug](#fix-a-small-bug). While it runs, pick **Add a feature** under **Starter examples**, and click **Start**. When each work item has an agent at work, such as Build on the fix and Plan on the feature, type this on the Coordinator page, in **Ask the coordinator**: `Two work items are open. Tell each one's running agent what the other one changes, and tell me whether they touch the same files.`
- **Works on:** `sample.py` and `notes.py`, through the two work items' agents. The messages change no file.
- **What you see:** The Inbox lists both work items, each with its own asks. The coordinator messages the running agent of each one, and each agent's **Messages** tab lists that message. The coordinator then answers in its Chat with both work items and the files that each one changes.
- **It worked when:** Both agents' **Messages** tabs show the coordinator's message, and the coordinator's Chat names both work items and says that they touch different files: `sample.py` and `test_sample.py` for the fix, `notes.py` and `test_notes.py` for the feature.

### Start from a Linear issue

- **Kind of work:** Small fix.
- **Needs:** Linear connected in Cowork. On the sample project's page in Cowork, the **Connections** card names your Linear connection and your team's **Linear team key**.
- **Do:** In your Linear team, create an issue titled `Collapse repeated hyphens in slugify`, with the description `slugify("Hello,  World") returns "hello---world". It should return "hello-world".` Copy the issue's link. In the Start box, pick the sample project and **Small fix**, paste the link alone, and click **Start**.
- **Works on:** `sample.py`. The Linear issue is the work item's source.
- **What you see:** The work item takes the issue's ID as its title. Plan reads the issue through your Linear connection. The item already has an issue, so Plan drafts no new ticket. The rest runs as in [Fix a small bug](#fix-a-small-bug).
- **It worked when:** Plan's draft quotes the issue's description, and on the work item's branch `slugify("Hello,  World")` returns `hello-world`.

## Add an example

Copy this block under [The examples](#the-examples), add its row to the table, and fill in each part:

```markdown
### <What the example does, as a verb>

- **Kind of work:** <Small fix, Feature, General, PR review or Debug, or None for a note or the coordinator>.
- **Type:** `<the sentence, word for word>`
- **Works on:** <the files or pull request, and whether anything changes in the repository>.
- **What you see:** <each stop where the user acts, in order>.
- **It worked when:** <a check anyone can run or read, with its result on `main` and after the run>.
```

An example must run on `main` as it is. If it needs a failing test, add the test in its own file or folder, so that it fails apart from the others. Run each new example once end to end before you merge it.

The Start page's **Starter examples** come from Cowork itself. They live in [`starterExamples.ts`](https://github.com/mindsdb/cowork/blob/factory-m0/src/renderer/cowork/factory/start/starterExamples.ts), with their sentences under `trySample` in Cowork's English strings. An example only this README lists still runs: type its sentence into the Start box.

## Run the tests

The tests need Python 3.9 or later and nothing else. On `main`, both commands fail on purpose:

| Command | On `main` | After the fix |
|---|---|---|
| `python3 -m unittest` | `FAILED (failures=2)`, both in `test_sample.py` | `OK`, after [Fix a small bug](#fix-a-small-bug) |
| `python3 -m unittest discover reading_time` | `FAILED (failures=1)` | `OK`, after [Debug a failing test](#debug-a-failing-test) |

The first command doesn't search `reading_time/`, so each example has its own failing test.

## What a run changes

A run writes its change on a branch in your clone, in `~/factory-sample`. An agent may then ask to push the branch, open a pull request, or post a comment:

- If you can't push to this repository, click **Deny**. The change stays on its branch in your clone.
- If you are a MindsDB member, you can allow a draft pull request. Close it and delete its branch when you are done, since every new clone brings the branches along.

## Keep the examples working

- Don't merge a fix for `slugify` or `reading_time/` into `main`. The failing tests are the examples.
- Keep [pull request 3](https://github.com/mindsdb/factory-sample/pull/3) open, and don't fix it. Its mistakes are what the reviewer should find.
