# Contributing

Thank you for helping improve Product Designer OS.

## Contribution standards

- Keep guidance practical, accurate and tool-independent.
- Explain why a practice matters, not only what to do.
- Distinguish required practices from context-dependent recommendations.
- Do not invent research, metrics, legal requirements or universal rules.
- Use inclusive language and consider accessibility throughout.
- Keep examples clearly labeled as illustrative.
- Write in plain professional English. Avoid filler and unnecessary jargon.

## Before submitting

1. Identify the user or team problem the change addresses.
2. Check whether an existing workflow, template or checklist should be updated.
3. Add a realistic example where it improves understanding.
4. Review links and file paths.
5. Check that the change does not conflict with the working agreements.
6. Add a changelog entry for meaningful changes.

## Run validation locally

Before opening a pull request, run:

```bash
python scripts/validate_docs.py
```

The same documentation checks run in GitHub Actions for pull requests and pushes to `main`. Also review the rendered Markdown on GitHub because automated checks cannot judge clarity, factual accuracy, accessibility quality or whether examples fit a real product context.

## Suggested pull request format

- **Problem:** What is unclear or missing?
- **Change:** What did you update?
- **Reasoning:** Why is this approach useful?
- **Impact:** Which phases or artifacts are affected?
- **Validation:** How did you check the change?
