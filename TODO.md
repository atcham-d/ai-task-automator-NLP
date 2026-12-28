# TODO

- [ ] Dockerise FlowAI: Dockerfiles for backend and frontend, plus a compose file for a local stack.
- [ ] Rotate every credential that was committed to git history (see "Credential rotation" below).
- [ ] Remove the committed secrets from git history (`git filter-repo`) and force-push. Needs a decision: it rewrites history on a public repo.
- [ ] Add a frontend test runner (none exists yet) and cover the workflow validator and the parse/load path.
- [ ] Encryption key rotation: re-encrypt stored integration secrets when ENCRYPTION_KEY changes.
- [ ] Trello webhook ownership: only run workflows owned by the user whose board sent the event.
- [ ] Duplicate Trello deliveries: record processed action IDs so retries do not run actions twice.
- [ ] Execute workflow conditions (currently stored but not run).
- [ ] Email/SMTP and Trello actions (currently raise "not yet implemented").
- [ ] Set the README `/api/docs` link to the deployed backend URL.

## Credential rotation

These values were committed in `backend/.env` in past commits of this public repository (checked with `git log -G`). Treat them as exposed:

- `SUPABASE_KEY` and `SUPABASE_JWT_SECRET`: rotate in the Supabase dashboard. Rotating the JWT secret signs out every user.
- `SECRET_KEY`: generate a new value. This invalidates existing tokens.
- `ENCRYPTION_KEY`: treat as exposed now. Anyone with the git history and read access to the database can decrypt stored integration secrets. Rotating it makes those secrets unreadable, so users must re-enter their integrations afterwards. This is a decision for the owner: rotate now and ask users to re-enter, or keep it until re-encryption is built and accept the risk meanwhile.
- A bearer token that was hard-coded in `backend/test_insert.py` (removed in this branch). Rotate it, and identify which account it belonged to.
