# Daily deployment with GitHub Actions

`.github/workflows/deploy.yml` deploys the site once a day at 23:07 UTC (5:07 PM in Monterrey). It first asks whether `main` changed since the last successful scheduled deploy; if not, the run stops after a few seconds. Otherwise it runs the grounding checks (`grounding.yml`, called as a reusable workflow) and uploads `src/` over FTPS. It can also be started by hand from the Actions tab; a manual run is a dry run unless `dry_run` is unticked.

Merging to `main` deploys nothing at once: the next daily run picks it up. `deploy/deploy.ps1` stays as the local way to deploy from the lab computer.

## What runs when

| Event | Grounding checks | Upload |
| --- | --- | --- |
| Pull request | Yes (an older unfinished run on the same pull request is cancelled) | Never |
| Push to `main` | No (the daily deploy runs them) | Never |
| Daily schedule, always on `main` | Only when `main` changed since the last successful scheduled run | A real deploy of the tip of `main` |
| Manual run on `main` | Yes | Dry run by default |
| Manual run on any other branch | Yes | Never |

Deploys never overlap: they share one queue (`concurrency: deploy`), and a running deploy is never cancelled.

## Safeguards

- **Right folder, before any upload.** `deploy/check-target.sh` lists `DEPLOY_DIR` and requires `informatico.css` and `index.html` there. On a real run it then uploads one small file holding a random token, reads it back from https://informatico.ai/, and deletes it. If the live site does not serve it, the run stops before uploading anything else. (An FTP account rooted in the wrong folder would otherwise report success while the site stays unchanged.)
- **Partial uploads.** FTP hosting cannot swap a whole site at once. If an upload stops partway, the run fails and says so; the next daily run uploads again, because only successful scheduled runs count as deployed.
- **Rolling back.** Run Deploy by hand on `main` with `dry_run` unticked and `commit` set to the last good commit of `main` (full SHA). The site stays at that commit until `main` changes again.
- **Nothing private in the logs.** This repository is public, and so are its Actions logs. The server name, its address and the login are secrets, which GitHub masks.
- **Optional daily approval.** Merged changes go live at the next daily run without anyone reading them first. To approve each deploy, tick **Required reviewers** on the `production` environment and add yourself; every daily run then waits for your OK.

## One-time setup

1. Create the environment: **Settings → Environments → New environment → `production`**, and under **Deployment branches and tags** choose **Selected branches** with the rule `main`. Leave **Required reviewers** off unless you want to approve every daily run (see Safeguards).
2. Secrets, stored in the `production` environment so only the deploy job can read them (each command prompts for the value):

   ```
   gh secret set DEPLOY_HOST --env production -R senseiewok/informatico.ai
   gh secret set DEPLOY_USER --env production -R senseiewok/informatico.ai
   gh secret set DEPLOY_PASSWORD --env production -R senseiewok/informatico.ai
   gh secret set DEPLOY_CONNECT_TO --env production -R senseiewok/informatico.ai
   ```

   `DEPLOY_CONNECT_TO` is the `server` value from `deploy.local.json`: a name whose DNS answer is the server's address. Leave it unset when `DEPLOY_HOST` itself resolves to the server.

   `DEPLOY_HOST` must be a name the server certificate covers: the same name `deploy.ps1` connects to (`informatico.` followed by the certificate domain from `deploy.local.json`, or the server name itself when it already ends with that domain).

3. Variables:

   | Variable | Example | Meaning |
   | --- | --- | --- |
   | `DEPLOY_DIR` | `informatico.ai/` | Upload folder relative to the FTPS login folder. `informatico.ai/` when the login lands in the cPanel home (as `deploy.ps1` assumes), `./` when it lands in the site's document root. Must end with `/`. |
   | `DEPLOY_PORT` | `21` | Optional. |
   | `DEPLOY_PROTOCOL` | `ftps` | Optional. `ftps` or `ftps-legacy`; never plain FTP. |

4. Rehearse: run Deploy by hand on `main` with `dry_run` ticked (the default). It checks the folder and lists what would change, uploading nothing. The first real run uploads every file once, because the server has no sync-state file yet; after that only changed files go up.
5. Before the first real run, make sure the server's `.htaccess` has sections 4 and 4a of `deploy/htaccess.txt`, so the sync-state file is never served. The last step of each deploy checks this.
