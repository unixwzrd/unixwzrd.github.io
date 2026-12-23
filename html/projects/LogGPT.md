---
layout: project
title: "LogGPT and LogGPT Plus for Safari"
appstore_link: https://apps.apple.com/us/app/loggpt/id6743342693
category: LogGPT
project_intro: |
  Save the ChatGPT conversation you'll want to come back to. LogGPT exports structured JSON from Safari on Mac, iPhone, and iPad.

  **LogGPT:** Keep the conversation itself. **LogGPT Plus:** A one-time in-app upgrade that also saves available generated and uploaded files, with the conversation and an artifact manifest, in one ZIP-compatible `.lgpt` archive.

  [Get LogGPT on the App Store](https://apps.apple.com/us/app/loggpt/id6743342693), follow the [iPhone and iPad guide](/projects/LogGPT/ios-guide/), or see how [Extract Chat](/projects/extract-chat/) turns an export into a readable archive.
permalink: /projects/LogGPT/
image: /assets/images/projects/LogGPT/LogGPT-Plus.png
excerpt: "Save ChatGPT conversations from Safari on Mac, iPhone, and iPad. Export JSON with LogGPT, or keep selected available files with the conversation in a ZIP-compatible .lgpt archive with LogGPT Plus."
---

## Local Archives for ChatGPT Conversations and Artifacts

ChatGPT conversations often contain research, troubleshooting history, writing drafts, decisions, and project context that are easy to lose inside a hosted chat interface. **LogGPT for Safari** exports supported ChatGPT conversations as structured JSON so you can keep your own archive and decide what to do with it next.

**LogGPT Plus** is a one-time in-app upgrade to the same app, not a separate download. Choose available generated files, uploaded files, or both. Plus packages the selected files with the conversation JSON and an artifact manifest in one ZIP-compatible `.lgpt` archive. The manifest records what was saved, skipped, or unavailable.

Enable LogGPT in Safari and allow it on the conversation site. Use the conversation's download button or choose **Download current conversation** from LogGPT's Safari toolbar menu. On Mac, find the export in Safari's configured download location. On iPhone or iPad, use **Save LogGPT to Files** in Safari's Share menu to save to your device or iCloud Drive.

## Why It Matters

AI chat history becomes more useful when it is portable. Exported conversations can be reviewed, backed up, searched, converted, chunked, or reused in local-first workflows instead of remaining trapped in a browser tab.

LogGPT fits the broader Distributed Thinking Systems stack as the capture layer for ChatGPT history and associated files. [Extract Chat](/projects/extract-chat/) can process the exports offline into readable Markdown or HTML with local artifact references, and tools such as [VenvUtil](/projects/venvutil/) can help process larger archives for local AI and data workflows.

## Key Features

- **Export supported ChatGPT conversations** as structured JSON with a single click
- **Support ChatGPT Work artifacts**, including generated images, workspace-linked files, and uploaded attachments
- **Export Dots conversations** from the main timeline, with directly attached available files in Plus; linked task histories and nested replies are excluded
- **Choose generated content, uploaded content, or both** with LogGPT Plus
- **Download one portable ZIP-based `.lgpt` archive** containing the JSON, selected artifacts, and an artifact manifest
- **Start an export from the Safari toolbar popup** when the conversation's in-page download button is missing
- **See artifact counts and file-by-file progress** while LogGPT Plus prepares large archives
- **Cancel an unfinished export safely** without producing a partial browser download
- **Keep partial archives useful** when an individual artifact cannot be downloaded, with the failure recorded in the manifest
- **No separate LogGPT account or cloud service:** the extension uses your existing Safari session and prepares the export on your device
- **Works with local processing tools** for review, conversion, chunking, and archival workflows
- **Supports context transfer** by making it easier to split exported files and reuse selected context in a new session

## Development & Availability

LogGPT is available on the [App Store](https://apps.apple.com/us/app/loggpt/id6743342693) for Mac with macOS 14 or later, iPhone with iOS 16 or later, and iPad with iPadOS 16 or later. Basic JSON export does not require Plus. To restore the upgrade, use the Apple Account that purchased it.

LogGPT is open-source software distributed under the [MIT License](https://github.com/unixwzrd/LogGPT/blob/main/LICENSE). Third-party components retain their respective licenses.

For details on **installation, usage, and technical documentation**, refer to the project's **[README](https://github.com/unixwzrd/LogGPT)**.

If you need help building local archive, conversion, or AI analysis workflows around exported chat history, [get in touch](/contact/).

{% if jekyll.environment == 'development' and site.unpublished == true %}
{% assign continuity_preview = site.posts | where: 'permalink_slug', 'carry-an-ai-conversation-into-a-new-chat' | first %}
{% if continuity_preview %}
[Preview the LogGPT 1.5.0 update: Claude in Safari]({{ continuity_preview.url | relative_url }}).
{% endif %}
{% endif %}





