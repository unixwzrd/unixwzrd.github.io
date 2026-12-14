---
layout: post
title: "After the HashiCorp incident, what can your Terraform job change?"
date: 2026-12-14 08:00:00 -0600
category: Secrets-Kit
categories: [technology]
permalink_slug: after-the-hashicorp-incident-what-can-your-terraform-job-change
short_link_basis: "/projects/Secrets-Kit/_posts/2026-12-14-after-the-hashicorp-incident-what-can-your-terraform-job-change.md"
short_url: "https://unixwzrd.ai/s/8f9d5e6cec/"
tags: [security, secrets-management, local-first]
published: false
preview_list: true
excerpt: "Stopping a deployment job and revoking its access are different operations. HashiCorp's disclosures make that distinction worth testing before you need it."
image:
  path: /assets/images/blog/secrets-kit/hashicorp-terraform-hero.png
  width: 1672
  height: 941
  alt: "Two separate clocks accompany a paused deployment job and a cloud credential. The headline asks: The job stops. Does access? A framed Secrets Kit padlock-and-terminal badge sits at lower right."
---

*Reporting checked December 14, 2026. The latest official incident update located was December 11; the investigation was ongoing in that update.*

If I had to stop our deployment jobs this morning, which credentials would keep working without them? I'd want that answer before I started rotating keys. I build Secrets Kit, so I have a commercial interest here. The question applies to my software too: storing a credential and controlling what it authorizes are different jobs.

## What HashiCorp has disclosed

HashiCorp identified malicious activity in its CI systems on December 5 and published [HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-11-2026/78844/1) on December 7. Its December 8 review found no evidence that the Signore1 signing key was compromised or exfiltrated, and no unauthorized successful release-signing activity in the December 4-8 records reviewed.

On December 9, HashiCorp disclosed unauthorized access within HCP Terraform and suspended services. Its December 11, 18:25 UTC update said a small subset of customers were impacted and notified directly; services were still suspended at that update. The [status record](https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W) repeats that account.

HashiCorp excluded self-managed/on-premises products, including self-hosted Vault and Terraform, from that unauthorized access and reported no evidence of compromised published releases. Those statements do not establish a path from the CI systems into HCP Terraform, or identify which customer data or credentials were accessed. I would not fill those gaps with guesses.

## Follow one workspace's authority

Consider a hypothetical workspace that deploys a web application. One setup saves a long-lived cloud-provider key as a [workspace variable](https://developer.hashicorp.com/terraform/cloud-docs/variables). Another uses [dynamic provider credentials](https://developer.hashicorp.com/terraform/cloud-docs/dynamic-provider-credentials): a trusted run identity obtains temporary access for each run. HashiCorp supports this approach, including permission scoping by workspace and run phase.

For each setup, write down four answers:

1. **Who can request or retrieve the credential?** Include the run identity and any identity allowed to change its configuration or trust policy.
2. **What can it change?** Trace the actual permissions to resources. A plan identity need not have the same authority as an apply identity.
3. **When does access end?** Record the key's lifetime or session expiry, and whether the identity can obtain another credential.
4. **Who can stop it without the deployment service?** Identify an authorized operator and the provider-side controls they can still reach during a suspension.

Pausing the workspace does not, by itself, disable a saved provider key. Temporary access reduces the lifetime of an issued credential; it does not make the issuing identity harmless. For example, [AWS documents](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_disable-perms.html) how permissions can be denied for existing temporary sessions. Preventing new sessions is a separate part of containment.

This is an exercise, not a proposed reconstruction of the incident. Inventory the workspace's dependencies, check vendor notices and audit records, then prioritize confirmed or plausible exposures under your response plan. Include a revocation route that does not depend on the service you may need to suspend.

## Where local credentials fit

For secrets management, the closer HashiCorp comparison is [Vault](https://developer.hashicorp.com/vault/docs/about-vault/what-is-vault), not Terraform. Secrets Kit is not a replacement for infrastructure provisioning.

For a smaller job, such as a scheduled database export on a Linux VPS, Secrets Kit can supply a selected credential from the local store when the process starts. That keeps it out of the job script. The receiving process can still expose it, and local storage does not protect a compromised runner or revoke the database account.

The [PostgreSQL walkthrough](/projects/Secrets-Kit/2026/11/27/run-a-postgresql-job-without-putting-its-password-in-the-script/) shows how to pass a password to `psql` without putting it in the script.

Remote Secret Sync forwards encrypted changes between authorized peers. An unavailable relay can delay updates; locally stored credentials do not automatically become invalid. None of this establishes that Secrets Kit would have prevented the HashiCorp incident.

Before choosing where a secret lives, find out who can use it, what it permits, and who can turn that permission off.

[When do two machines need Remote Secret Sync?](https://unixwzrd.ai/projects/Secrets-Kit/remote-sync/)

