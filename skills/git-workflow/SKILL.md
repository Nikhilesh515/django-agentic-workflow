# Skill: Git Workflow

## When to Load
- Creating branches
- Writing commit messages
- Opening pull requests

## Branch Creation
```bash
git checkout develop
git pull origin develop
git checkout -b feature/JIRA-123-user-profile
```

## Commit Message
```
feat(user): add user profile endpoint

Adds GET /api/v1/users/{id}/profile/ to retrieve a user's profile.
Includes serializer, viewset action, and tests covering 200, 401, 403.

Closes JIRA-123
```

## PR Description Template
```markdown
## What
[One paragraph: what this PR does]

## Why
[Motivation: ticket, problem solved]

## How
[Key implementation decisions]

## Testing
- [ ] Unit tests added
- [ ] API tests added
- [ ] Manual testing done

## Checklist
- [ ] Branch up to date with develop
- [ ] CI green
- [ ] Reviewer assigned
- [ ] Documentation updated
```

## Checklist
- [ ] Branch from develop (or main for hotfix)
- [ ] Commit messages follow Conventional Commits
- [ ] Commits are atomic
- [ ] No secrets committed
- [ ] CI passes locally
- [ ] PR description filled out