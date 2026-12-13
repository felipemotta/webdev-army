# Create a website from the skeleton

A skeleton is a normal website repository with the Army and its environment already present. Its contents are pinned to the checked-out core version. It contains no sample brand or predetermined frontend framework.

## Use locally

From a reviewed v2.2.0 core checkout:

```bash
python scripts/create_skeleton.py ../my-website
cd ../my-website
git init
python scripts/army.py doctor
```

The destination must not exist. The exporter includes the agents, skills, project templates, policies, creative library, all three engine adapters and environment files. It excludes the core examples and core documentation. It validates static configuration, not live agent behavior.

## Publish a GitHub template (maintainer, one time)

1. Export to `../webdev-army-skeleton` using the same command. Review the files and licensing/redistribution rights first.
2. Create an empty GitHub repository named `webdev-army-skeleton`. Do not initialize it with a README.
3. From the exported folder initialize Git, commit and push. Replace OWNER below with your account.

```bash
git init
git add .
git commit -m "Initialize WebDev Army v2.2.0 skeleton"
git branch -M main
git remote add origin https://github.com/OWNER/webdev-army-skeleton.git
git push -u origin main
```

4. In GitHub Settings → General, enable Template repository. Users can now choose Use this template → Create a new repository, then open Code → Codespaces or clone locally.

This release provides the exporter, not a remotely created template. Do not publish private business context, credentials or unlicensed material. Update the template from a reviewed core release; existing websites do not automatically inherit later changes.

[GitHub template and Codespaces guidance](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/setting-up-your-repository/setting-up-a-template-repository-for-github-codespaces)
