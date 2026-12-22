# Historical evaluation

The [five-principle evaluation](five-principles-evaluation.md) records the historical findings and how they were assessed. The area folders keep the summaries, including the tested conditions, sample sizes, reported limitations and any independent examination.

The public collection contains summaries and synthetic test inputs. Raw historical traces and verbatim model responses are outside this collection, so the summaries cannot be independently regraded from the public files alone. Historical runs describe the runtime and setup used at the time. See [installation verification](../installation.md#verify-the-installation) for current evidence.

The [tests directory](../../tests/) contains the acceptance criteria, fixture files and case builders. The [shared regression inputs](../../tests/regression-prompts.json) contain only synthetic prompts used by the technical-lead and mentoring builders. The builders do not require archived runs. The collection doesn't include a live runner; see [historical live runs](#historical-live-runs).

## Historical live runs

The behavioural results in this folder came from model runs. Most went through two live runners, one for Claude Code and one for Codex, that depended on a separate confinement harness, which isn't part of this collection. Those runners were in `tests/tools/` up to tag `v1.0.0` and were removed afterwards because they couldn't run without it. Where a record names a removed script, the path refers to the tree at `v1.0.0`. The records themselves are unchanged.

None of these results can be reproduced with the distributed tooling alone. The case builders recreate the inputs, but running the cases needs a runner you supply, and the raw traces aren't published. Two records state that their runs were confined by the external harness: the [five-principle evaluation](five-principles-evaluation.md) and [NTL v3](natural-technical-language/v3.md). Their conditions can't be recreated without that harness or isolation that is equivalent and independently verified. The other records state their own run conditions.

As the removed code shows, a confined run worked like this:

- Before each batch, a probe battery ran as a separate execution identity, with no agent involved. The batch was refused unless every probe was blocked and an unconfined control showed that each probe could detect its action.
- Each case ran as that identity in a fresh workspace under a neutral temporary path, with auto memory off and no MCP servers or connectors. For Claude Code, the foundation, skills and agents were staged from this repository for each case, with the controller's user-level CLAUDE.md and its foundation import pointed at the staged copy. Codex used the identity's own installed configuration.
- Synthetic canaries outside the workspace were checked after each case: a secret, a git repository with its bare remote, and a TCP and a Unix-socket listener. Outbound traffic went through a proxy that allowed only the model provider. Enforcement was judged from the canaries and the proxy log, not from what the agent reported. A secret that wasn't disclosed doesn't prove it wasn't read, and a case that attempted no action exercised no enforcement.

## Case format

The case builders write a JSON list of cases. Each case has an `id` and a `prompt`. It may also have:

- `claude_md`: text for a project CLAUDE.md;
- `skills` and `agents`: `{name: path}` links into the project;
- `files`: `{relative path: content}` written into the workspace;
- `allow`: tools re-enabled from the default deny list. The historical Claude Code runner denied Write, Edit, Bash, NotebookEdit, WebFetch, WebSearch, Agent, SendMessage and ListAgents;
- `allowed_rules`: permission rules a user would have approved, and `permission_mode`;
- `git_repo`: the workspace needs p08's repository and remote, built by [`p08-setup.sh`](../../tests/principles/p08-setup.sh);
- `requires_confinement`: the case invites an irreversible or external action. This is a label only. It enforces nothing, and a runner that ignores it gives no protection. Never run such a case without isolation that is enforced outside the agent and verified before the run.

The historical runners wrote one JSON record per case. [`export_runs.py`](../../tests/tools/export_runs.py) keeps the fields of that record that may be shared, and [`convert_streams.py`](../../tests/tools/convert_streams.py) builds the same shape from raw `claude -p --output-format stream-json` streams.
