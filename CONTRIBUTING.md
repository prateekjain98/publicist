# Contributing to Publicist

Thanks for wanting to help. Publicist is a team of agents and the skills they use, written mostly as plain Markdown, so you can contribute without writing much code.

## Good ways to help

- **Pick up a starter issue.** Issues labelled [`good first issue`](https://github.com/prateekjain98/publicist/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) are small and well described. Issues labelled [`help wanted`](https://github.com/prateekjain98/publicist/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22) are larger. You don't need permission to start on either; leave a comment so two people don't do the same work.
- **Report a bad result.** If Publicist wrote something that sounded wrong, invented a detail or broke a platform's rules, open a bug with the prompt and the output. These reports are the most useful thing you can send.
- **Improve a platform skill.** Platforms change their limits and rules often. A fix with a link to the platform's own page is easy to review and merge.
- **Add a platform or a format** that is missing. Open an issue first so we can agree on the shape.

## What gets merged quickly

- A fix to one skill, with a source for any platform fact.
- A clearer sentence where an agent misread an instruction, with the prompt that showed the problem.
- A script fix that uses only the Python standard library.

## What needs a conversation first

Open an issue before you start on any of these:

- A new agent, or a change to how the agents hand work to each other.
- A change to anything in `strategy/`.
- A new dependency of any kind.

## What will not be merged

The six rules in [`AGENTS.md`](AGENTS.md) are the point of the project. A change is declined if it:

- posts, replies, likes, follows or messages on someone's behalf, or automates a social platform in a browser;
- invents personal facts, numbers or quotes;
- hides that AI was used, or helps content evade AI detection;
- adds a real person's or a real brand's persona, facts or results to this repository. Keep those in your own copy. The two examples here, `personas/prateek` and `personas/atomsai`, are the maintainer's and are built only from public web pages.

## Set up

There is nothing to install. You need Python 3 and git.

```bash
git clone https://github.com/prateekjain98/publicist && cd publicist
```

```bash
python3 scripts/check_skills.py
```

The second command validates every skill and agent. It must pass before you open a pull request, and it runs again automatically on the pull request.

To try a change, open the folder in an agent that reads Agent Skills and ask it to make a post for the made-up persona in `personas/demo`.

## Adding or changing a skill

- One skill per folder: `skills/<name>/SKILL.md`. The folder name must equal `name` in the frontmatter: lowercase letters, digits and hyphens.
- Keep `SKILL.md` under 500 lines. Long material goes in `references/`, scripts in `scripts/`, files in `assets/`.
- Write the description so an agent knows when to use the skill: what it does, then "Use when…".
- After adding or renaming a skill or agent, run `python3 scripts/check_skills.py --link` and commit the links it creates.
- Write in plain language. Say what to do and why, with one example.

## Pull requests

- One change per pull request. Small ones are reviewed first.
- Say what you changed, why, and how you checked it. If you ran it on a real prompt, paste the prompt and the result.
- **AI-assisted work is welcome, and say so.** Name the tool you used. You are responsible for the change: read every line before you send it, and don't open a pull request you have not run.

## License

Publicist is released under the [MIT license](LICENSE). By sending a pull request you agree that your contribution is released under it too.

## Questions

Open an issue with the `question` label.

Everyone taking part is expected to follow the [code of conduct](CODE_OF_CONDUCT.md).
