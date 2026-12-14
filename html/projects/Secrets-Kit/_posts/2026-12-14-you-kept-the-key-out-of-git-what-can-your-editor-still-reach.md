---
layout: post
title: "You kept the key out of Git. What can your editor still reach?"
date: 2026-12-14 11:00:00 -0600
category: Secrets-Kit
categories: [technology]
permalink_slug: you-kept-the-key-out-of-git-what-can-your-editor-still-reach
short_link_basis: "/projects/Secrets-Kit/_posts/2026-12-14-you-kept-the-key-out-of-git-what-can-your-editor-still-reach.md"
short_url: "https://unixwzrd.ai/s/7f7a0ae780/"
tags: [security, secrets-management, developer-tools, local-first]
published: false
preview_list: true
excerpt: "GitHub's account of a token stolen through an editor extension raises a different question from a leaked key in source code: what can programs on your workstation reach?"
image:
  path: /assets/images/blog/secrets-kit/clean-repo-exposed-token-hero.png
  width: 1672
  height: 941
  alt: "A code editor marked clean sits beside a running process holding a brass key, with an outward connection. The headline reads Clean repo. Exposed token. A framed Secrets Kit padlock-and-terminal badge appears at lower right."
---

*Sources checked December 14, 2026. GitHub's December 10 update describes a May incident, not a new December intrusion.*

One reason I wrote Secrets Kit was a GitHub search for references to OpenAI API keys. I remember enough matching text to make me stop and look twice. Some matches could have been examples, placeholders, or variable names. I couldn't tell how many represented usable credentials. What I wanted was a way to write a script without pasting a key into it.

Then I read GitHub's account of a token stolen from an employee's laptop. What would keeping it out of source code have done in that case?

## What GitHub reported

In its [December 10 account](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/), GitHub says a malicious release of the Nx Console editor extension, version 18.95.0, stole a GitHub CLI OAuth token from an employee's laptop on May 18. This was not an OpenAI key found in public code.

GitHub says the attacker used that token and additional credentials to copy approximately 4,300 internal repositories and run unauthorized Actions workflows in 11 internal repositories. Its review found some customer-provided information in the copied internal files, primarily operational and administrative information, sometimes including personal details. GitHub reported no evidence of access to customer enterprises, organizations, repositories, or their data. Those are different scopes of exposure.

December 10 was the date of the update and direct notifications to affected enterprise customers. GitHub considers the incident contained as of May 23. This is not a reason to assume every GitHub user needs to rotate everything today; follow any notice you received and investigate exposure relevant to your own systems.

## A clean repository is one boundary

A credential committed to Git can survive in history after someone deletes the line. [GitHub's secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning) searches that history for supported credential types. Scanning is useful, but it does not establish that every program on the developer's computer is trustworthy.

The second problem is a credential available outside the repository: in a local file, an authenticated tool, or a running process. Malicious code can target those places without finding a secret in your script. Passing a secret at launch changes where it appears. It does not make the receiving process safe.

## Respond to the exposure you actually have

**If an API key you own was exposed**, revoke or rotate it with the issuer. Review usage and billing for activity you don't recognize, replace the credential in authorized jobs, then address copies in source, logs, and history. Deleting text does not invalidate the key. [OpenAI's safety guidance](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) recommends immediate rotation when a key may have leaked, alongside usage monitoring.

**If a workstation may have been affected**, check its extension history against the [Nx advisory](https://github.com/nrwl/nx-console/security/advisories/GHSA-c9j4-9m59-847w) and follow the incident-response guidance. The advisory identifies 18.95.0 as compromised and 18.100.0 as the patched version; its remediation also addresses persistence and reachable credentials, not just updating the extension. Contain the affected system, preserve evidence, and replace credentials from a trusted environment. Giving fresh tokens to a machine that still runs credential-stealing code can undo the recovery.

For prevention, I'd inventory which programs receive each credential, what it permits, how long it works, and who can revoke it. Use narrowly scoped permissions, supported expiration controls, and scanning. Treat editor extensions as dependencies you are authorizing to run, not just features you are adding to a toolbar.

## Where Secrets Kit helps and where it doesn't

Secrets Kit helps keep selected credentials out of scripts. I would not claim it would have stopped this theft or that a paid relay protects a compromised endpoint.

In our PostgreSQL example, the password stays out of the script and command arguments, but `psql` receives it in its environment. The parent environment passes through too. That is credential handoff, not process isolation. The walkthrough demonstrates a local command, not a scheduled export or remote synchronization.

[Run a PostgreSQL job without putting its password in the script.](/projects/Secrets-Kit/2026/11/27/run-a-postgresql-job-without-putting-its-password-in-the-script/)

