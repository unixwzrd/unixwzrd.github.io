---
layout: project
title: "Extract Chat"
category: extract-chat
project_intro: |
  Turn an export from [LogGPT](/projects/LogGPT/) into a conversation you can read, search, and reuse. Extract Chat converts supported JSON, `.lgpt`, and ZIP archives locally into HTML or Markdown and links to available files.

  [See the Mac walkthrough](/projects/extract-chat/macos/) for drag-and-drop conversion, batches, and custom HTML styling. The native converter targets Apple silicon Macs running macOS 14 or later and is not yet available on the App Store. It is a separate app from the LogGPT Safari extension.
image: /assets/images/projects/extract-chat-banner.png
permalink: /projects/extract-chat/
excerpt: "Convert supported AI conversation exports to readable HTML or Markdown locally, keep available files linked, and prepare numbered Markdown chunks for another conversation."
---

## From export to readable archive

Use [LogGPT for Safari](/projects/LogGPT/) to capture the conversation. Then open the Basic JSON or Plus archive in Extract Chat on Mac. HTML gives you a readable local transcript with links to saved artifacts. Markdown gives you plain text for editing, indexing, or reuse. Conversion does not fetch missing attachments.

Basic JSON is enough to make numbered Markdown continuity chunks. Plus adds the available files you selected at export. To carry an attachment into another chat, review it and attach it separately; a reference to a local file does not upload it.

## Command-line option

The [command-line edition](https://github.com/unixwzrd/extract-chat#installation) is available separately for scripting and batch workflows.

{% if jekyll.environment == 'development' and site.unpublished == true %}
{% assign extract_preview = site.posts | where: 'permalink_slug', 'extract-chat-1-1-claude-pdf-and-interactive-charts' | first %}
{% if extract_preview %}
[Preview the Extract Chat 1.1.0 update: interactive charts, PDFs and conversation handoffs]({{ extract_preview.url | relative_url }}).
{% endif %}
{% endif %}

{% assign extract_chat_privacy = site.pages | where: 'url', '/Policies/Privacy_Extract_Chat/' | first %}
{% assign extract_chat_terms = site.pages | where: 'url', '/Policies/Terms_Extract_Chat/' | first %}
{% if extract_chat_privacy and extract_chat_terms %}
## Privacy and terms

[Privacy Policy](/Policies/Privacy_Extract_Chat/) · [Terms of Use](/Policies/Terms_Extract_Chat/) · [MIT License](https://github.com/unixwzrd/extract-chat/blob/main/LICENSE)

{% endif %}



