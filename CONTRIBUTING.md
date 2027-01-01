# Contribution workflow

1. Claim a GitHub issue; record permitted paths and acceptance tests. Check other open issues/draft PRs for overlap.
2. Start a short-lived issue branch/worktree off current main. Edit only assigned paths. If scope expands, get owner approval first.
3. Run `python tools/prepare_workspace.py` and product build/test commands inside .workspace. Never edit generated workspace or contract outputs directly.
4. Open a draft PR early. Include Issue: #number and Scope: product, build, dependency or governance (only the needed scopes), contract impact, tests and remaining gaps. Update ADM_REVISION only via a reviewed dependency PR.
5. Require green CI, independent owner review and up-to-date main before squash merge. Do not force-push shared branches. Delete merged branch and release issue claim.

Maintainer: @BerretW until real teams are assigned. Enable branch protection in GitHub settings once review/CI checks are established.
