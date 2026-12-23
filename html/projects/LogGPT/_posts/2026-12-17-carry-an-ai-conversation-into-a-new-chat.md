---
layout: post
title: "LogGPT 1.5.0: Take Claude with you, too"
date: 2026-12-17
category: LogGPT
categories: [technology]
content_type: release
release_version: "1.5.0"
release_status: preview
permalink_slug: carry-an-ai-conversation-into-a-new-chat
short_link_basis: "/projects/LogGPT/_posts/2026-12-17-carry-an-ai-conversation-into-a-new-chat.md"
short_url: "https://unixwzrd.ai/s/6675a6e173/"
published: false
preview_list: true
tags: [loggpt, loggpt-plus, safari-extension, chatgpt, data-portability]
image: /assets/images/projects/LogGPT-banner.png
excerpt: "Save a Claude or ChatGPT conversation in Safari on Mac, iPhone or iPad. Take the JSON alone, or use LogGPT Plus to pack the files you sent and the ones you got back."
---

**[Get LogGPT on the App Store](https://apps.apple.com/us/app/loggpt/id6743342693)** - available now for Mac, iPhone and iPad.

**Already have LogGPT?** Version 1.5.0 will be a free update when it's released. If you've already bought LogGPT Plus, you won't need to buy it again.

Several people have sent me links to browser extensions that download Claude conversations. The question was usually some variation of "Why can't I do that with LogGPT?"

Well, that's what I've been working on. **LogGPT 1.5.0 adds Claude to the same Safari extension you use for ChatGPT**, with or without Plus.

<!--more-->

## Seven out of twelve wasn't good enough

I signed up for a free Claude account and asked it to show me what it could do. We wound up with a fictitious coffee shop, a spreadsheet, a PDF, some artwork and, for good measure, a parabola I could move around. I sent Claude a couple of screenshots and a PDF of my own.

The first time I tried to save the conversation, I got seven turns. There were twelve.

I could get all twelve by scrolling back to the beginning. Fine for a twelve-turn conversation. Try that with one you've been working in for six months.

That's why LogGPT checks the conversation history before it saves a Claude export. You don't have to scroll back through the entire chat to get the earlier exchanges. If LogGPT can't verify the history, it'll tell you. Reload that conversation and try again.

## Same button, one new permission

Safari treats ChatGPT and Claude as separate websites. If you've already allowed LogGPT on ChatGPT, you'll need to allow it on **claude.ai** as well.

<figure class="project-screenshot" style="max-width:22rem; margin-inline:auto">
  <a href="{{ '/assets/images/projects/LogGPT/loggpt-1-5-safari-setup.webp' | relative_url }}" target="_blank" rel="noopener noreferrer">
    <img src="{{ '/assets/images/projects/LogGPT/loggpt-1-5-safari-setup.webp' | relative_url }}" width="1160" height="1440" loading="lazy" decoding="async" alt="LogGPT on iPhone showing the Safari setup steps, including permission for ChatGPT or Claude.">
  </a>
  <figcaption>The setup screen in the iPhone build. If the button is missing on just one site, check that site's permission first.</figcaption>
</figure>

Open a private conversation in Claude while signed in, allow the extension and reload the page. Wait for the reply to finish. Click the LogGPT button in the conversation header, or open LogGPT from Safari's toolbar and choose **Download current conversation**. On the Mac, try moving the divider between the conversation and the artifact pane. The little button moves right along with it.

On iPhone and iPad, follow **Export ready** and use **Save LogGPT to Files**. You can pick a folder or set a default for subsequent saves. If you save to iCloud Drive, you can pick the file up on your Mac later. AirDrop works, too.

We've also brought the two apps into line on languages. LogGPT and Extract Chat have interfaces in English, French, German, Italian, Japanese, Portuguese, Simplified Chinese and Spanish. Your conversation stays in the language you wrote it in.

## Do I need Plus?

If you're interested in what was said, **the standard JSON export is enough**. You can use it to make a transcript, a PDF or a set of files for continuing the discussion in another chat with [Extract Chat for Mac](/projects/extract-chat/).

Now consider the coffee shop. I sent Claude a file. Claude sent me a different file. Six months from now, I'd like to have *both* of them, preferably without trying to remember what either one was called.

That's what **LogGPT Plus** is for. It's a one-time upgrade within LogGPT. You can see the counts and choose the uploads, the generated files, or both. You can still download just the JSON.

<figure class="project-screenshot" style="max-width:29rem; margin-inline:auto">
  <a href="{{ '/assets/images/projects/LogGPT/loggpt-1-5-archive-choices.webp' | relative_url }}" target="_blank" rel="noopener noreferrer">
    <img src="{{ '/assets/images/projects/LogGPT/loggpt-1-5-archive-choices.webp' | relative_url }}" width="950" height="926" loading="lazy" decoding="async" alt="LogGPT Plus on iPad offering a choice of generated files, uploads and web thumbnails for a ChatGPT example.">
  </a>
  <figcaption>The Plus dialog on iPad. This ChatGPT example has 17 generated files and 25 optional web thumbnails. The thumbnail option is specific to ChatGPT.</figcaption>
</figure>

The result is one `.lgpt` file. It's a standard ZIP archive containing the conversation JSON, the available files you selected and a manifest. If a file couldn't be retrieved, the manifest records that. A filename in a conversation isn't a copy of the file.

## Start in Claude. Carry on in ChatGPT. Or the other way around.

Suppose you've spent the morning working out whether to open the coffee shop earlier. You've already decided to leave Sunday alone. You'd like a second opinion on the weekday numbers without spending the first half hour explaining how you got there.

Save the conversation, then use Extract Chat to prepare numbered Markdown files for the new chat. If you want the other model to check the arithmetic, give it the actual spreadsheet as well. That works in either direction. You decide what goes across.

I've put the [step-by-step handoff and the interactive coffee shop charts in the Extract Chat 1.1.0 post](/projects/extract-chat/2026/12/19/extract-chat-1-1-claude-pdf-and-interactive-charts/). That's also where you'll find the answer to "How do I get a PDF?"

LogGPT is still open source. You'll find the [source code on GitHub](https://github.com/unixwzrd/LogGPT).

[LogGPT for Safari](/projects/LogGPT/) · [iPhone and iPad guide](/projects/LogGPT/ios-guide/) · [LogGPT on the App Store](https://apps.apple.com/us/app/loggpt/id6743342693)

