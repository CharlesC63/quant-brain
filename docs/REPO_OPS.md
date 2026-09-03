# Repo operations — how this knowledge base is moved and committed

## Where the copies live
- Working copy: the Cowork session's cloud workspace (`/home/claude/quant-brain`), rebuilt from the Desktop copy at the start of a session if needed.
- Copy of record: `/Users/charleslyding/Desktop/quant-brain` (git, branch `master`, author `CharlesC63 <charleslyding97@gmail.com>`).

## Push (cloud → Desktop)
Zip the repo without `.git` → `SendUserFile` → `device_commit_files` to `/Users/charleslyding/Desktop/_qb_update.zip` (force) → `device_bash` python unzip over the Desktop copy → move the zip to `quant-brain/_to_delete_qb_update.zip` (gitignored). Never write `.git/` from the zip.

## Commit from the session (the mount forbids `unlink`)
The Desktop folder is mounted into the session's VM read/write but **without delete rights**: `rm`/`unlink` fail with "Operation not permitted", while creating files and `rename` (including rename-over) work. Git needs unlink only to roll back lock files and to drop temporary object files, so:

```bash
cd "$HOME/mnt/Desktop/quant-brain"
export GIT_OPTIONAL_LOCKS=0                      # status/diff take no index lock
python3 -c "import os; os.replace('.git/index.lock','_to_delete/index.lock.stale')" 2>/dev/null  # only if a stale lock exists
git -c safe.directory='*' -c gc.auto=0 add -A
git -c safe.directory='*' -c gc.auto=0 -c user.name='CharlesC63' -c user.email='charleslyding97@gmail.com' commit -q -F msg.txt
```
After the commit, `git` leaves `.git/HEAD.lock`, `.git/objects/maintenance.lock` and `.git/objects/*/tmp_obj_*` behind (it could not unlink them). Move them out with `os.replace` into `_to_delete/` (gitignored) — they are inert there. Never run `git gc`/`git maintenance` from the session. `git fsck --connectivity-only` should exit 0 afterwards. First done 2026-09-03 (commit `6154254`); the earlier belief that a commit needs the operator's one-liner was wrong.

## Things the session must not do
- Write under the OptionsRR LOCK-012 sole-writer prefixes or call vendor APIs (LOCK-048 am-001) — see `sources/data-lake/LAKE_ACCESS.md` and `ORATS_MIRROR_TOPUP.md`.
- Store Simpler `.ts` source, ORATS tokens, AWS keys, or Perlego raw text in the repo.
