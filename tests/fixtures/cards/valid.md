---
id: naming-001
category: naming
title: snake_case for functions and variables
confidence: 0.8
evidence_count: 12
source_repo: my-repo
---
## Rule
Functions and variables use snake_case; classes use PascalCase.

## Example (from the developer's code)
```python
def load_user_profile(user_id: int) -> UserProfile:
    raw_profile = fetch_profile(user_id)
    return UserProfile.from_dict(raw_profile)
```

## Counter-example
```python
def loadUserProfile(userId):
    rawProfile = fetchProfile(userId)
    return UserProfile.fromDict(rawProfile)
```
