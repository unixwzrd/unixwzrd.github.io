---
layout: post
title: "The 1Password Breach: What Vault Encryption Doesn't Protect"
date: 2026-11-29 02:00:00 -0600
category: Secrets-Kit
categories: [technology]
permalink_slug: what-the-1password-breach-shows-about-credential-custody
short_link_basis: "/projects/Secrets-Kit/_posts/2026-11-29-what-the-1password-breach-shows-about-credential-custody.md"
short_url: "https://unixwzrd.ai/s/27749f4cbc/"
tags: [security, privacy, secrets-management, local-first]
excerpt: "1Password says its vaults were unaffected, but an attacker copied some customer account records. Those two facts tell us more about credential security than either one alone."
image:
  path: /assets/images/blog/secrets-kit/1password-breach-hero.jpg
  width: 1672
  height: 941
  alt: "The 1Password Breach: What vault encryption doesn't protect. A closed steel vault sits apart from server racks showing a warning, with a Secrets Kit banner in the lower-right corner."
discussion_prompt: "If your credential service were compromised tomorrow, what would still be outside its reach?"
---

When a password manager reports a breach, I ask what the attacker could read and what they could change. In its [November 25 disclosure](https://1password.com/blog/update-on-nov-2026-security-incident), 1Password says an attacker copied some customer account records, but vault contents and the keys that protect them were unaffected.

## What 1Password disclosed

1Password says it began investigating a compromised employee GitHub account on November 19. The attacker copied private source code, reached the company's build and deployment systems, and pushed malicious code to backend services. That code retrieved account records for a subset of customers. The records included names, sign-in email addresses, account metadata, and tokens from some invitation, provisioning, and account-recovery links. 1Password says those tokens were not enough on their own to access an account.

The company says account recovery keys, 1Password apps, and browser extensions were also unaffected. It advises customers to watch for phishing, not to change their account credentials because of this incident. 1Password has promised a fuller root-cause analysis once the investigation is complete.

## The vault is one boundary, not the whole system

Keeping vault keys out of the provider's hands is a meaningful design choice. The mistake would be to assume the same protection extends to everything the provider needs to operate: account records, recovery workflows, or the credentials its own build systems use. Some of those records aren't secrets in the cryptographic sense. They're still useful to someone trying to pass off a fake invitation as a real one.

I'd ask two questions of any credential system, including my own: **What can this service read? What can an identity inside it change?** The first question is about data and keys. The second is about authority. Encrypting the vault doesn't make a deployment identity less powerful. Requiring separate production approval, limiting what build identities can do, and using short-lived credentials tackle a different part of the problem. So does keeping less account and operational data in the first place.

## What we keep local with Secrets Kit

This is one reason I built [Secrets Kit]({{ '/projects/Secrets-Kit/' | relative_url }}) around credentials stored on your devices. You can use the client and synchronize between authorized peers on the same LAN without a hosted subscription. If you need to cross networks, optional [Remote Secret Sync (RSS)]({{ '/projects/Secrets-Kit/remote-sync/' | relative_url }}) forwards messages encrypted for the destination peer. The service doesn't hold your decryption keys or act as a central vault. It still handles account and connection information; encrypted messages don't mean the service has no metadata.

That choice moves some responsibility back to you. A compromised endpoint matters, and an application can still leak a password after you give it one. In the [PostgreSQL walkthrough](/projects/Secrets-Kit/2026/11/27/run-a-postgresql-job-without-putting-its-password-in-the-script/), the password stays out of the script and command arguments, but `psql` still receives it in its environment. That's the kind of boundary I want to be able to point to, rather than bury under the word *encrypted*.

The useful question isn't whether local or hosted wins every time. It's what a break-in at any one point would let someone read or change. If you can answer that for the vault, the endpoints, the hosted service, and the release pipeline separately, you're in a better position to decide what belongs where. Our [Security & Privacy notes]({{ '/projects/Secrets-Kit/security/' | relative_url }}) spell out those boundaries for Secrets Kit.

