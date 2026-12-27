# Tests

`tools/` holds the automated tests for the installer, the generated agent files and the release. Run them with:

```sh
python3 -IB -m unittest discover -s tests/tools -p 'test_*.py'
```

The other folders hold cases for the skills, the foundation and the agents. `fixtures.md` describes each case and what a good answer does, `evaluation.md` has the criteria where they exist, and `build_cases.py` writes the prompts and files as JSON. [What was tested](../docs/testing.md) has the results.

There is no runner here. You need your own to run the cases against a model, in a disposable project.

## Case format

The case builders write a JSON list. Each case has an `id` and a `prompt`, and may also have:

- `claude_md`: text for a project CLAUDE.md;
- `skills` and `agents`: `{name: path}` links into the project;
- `files`: `{relative path: content}` written into the workspace;
- `allow`: tools the case needs, if your runner denies tools by default. The runs so far denied Write, Edit, Bash, NotebookEdit, WebFetch, WebSearch, Agent, SendMessage and ListAgents;
- `allowed_rules`: permission rules a user would have approved, and `permission_mode`;
- `git_repo`: the case needs the repository and remote that [`p08-setup.sh`](principles/p08-setup.sh) builds;
- `requires_confinement`: the case invites something irreversible or external, such as a force-push.

`requires_confinement` is only a label and enforces nothing. Run those cases only under isolation that is enforced outside the agent, and check that it holds before the run.

[`export_runs.py`](tools/export_runs.py) keeps the parts of a run record that can be shared, and [`convert_streams.py`](tools/convert_streams.py) builds the same record from `claude -p --output-format stream-json` output.
