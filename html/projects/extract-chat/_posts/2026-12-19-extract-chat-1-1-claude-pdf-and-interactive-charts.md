---
layout: post
title: "Extract Chat 1.1.0: I saved the conversation. Can I still move the graph?"
date: 2026-12-19
category: extract-chat
content_type: release
release_version: "1.1.0"
release_status: preview
permalink_slug: extract-chat-1-1-claude-pdf-and-interactive-charts
short_link_basis: "/projects/extract-chat/_posts/2026-12-19-extract-chat-1-1-claude-pdf-and-interactive-charts.md"
short_url: "https://unixwzrd.ai/s/d1a1d2ac8b/"
tags: [macos, data-portability, markdown, chatgpt, loggpt-plus]
image: /assets/images/projects/extract-chat/extract-chat-1-1-banner.png
app_store_url: # Add the public Mac App Store URL when the listing goes live.
excerpt: "Reopen a chart and move the slider. Save a searchable PDF straight from the Mac app. Carry the work from Claude to ChatGPT, or back again, without starting over."
published: true
---

{% if page.app_store_url %}
**[Get Extract Chat on the Mac App Store]({{ page.app_store_url }})** - for Apple silicon Macs running macOS 14 or later.
{% else %}
**Extract Chat is coming soon to the Mac App Store.** You'll need a Mac with Apple silicon running macOS 14 or later.
{% endif %}

I asked Claude to draw me a parabola. It gave me a graph with three sliders so I could change the coefficients and watch the curve move. Pretty neat.

Then I downloaded the conversation, opened the HTML on my Mac and found a file ending in `.html.txt`.

Well, I could read the code. I still couldn't move the parabola.

<!--more-->

That little graph turned out to be a rather good test of what it means to *save* a conversation. If the point of the exercise was to see what happens when you change a value, a picture of the answer only gets you halfway there.

<link rel="stylesheet" href="{{ '/assets/css/extract-chat-demos.css' | relative_url }}">
<script defer src="{{ '/assets/js/chart.umd.js' | relative_url }}"></script>
<script defer src="{{ '/assets/js/extract-chat-demos.js' | relative_url }}"></script>

**Try it here.** Leave *a* at 1 and *b* at −2. Move *c* from −3 to −1 and watch where the curve crosses the horizontal axis. The roots go from −1 and 3 to about −0.414 and 2.414. **Reset** puts it back where it started.

{% include extract-chat-demo.html chart="quadratic"
   src="/assets/images/projects/extract-chat/quadratic-controls.webp"
   alt="Interactive quadratic preview with a set to 1, b to −2 and c to −1. The graph shows the two new roots." %}

**Extract Chat 1.1** is a substantial update to the Mac app. It reads Claude exports alongside ChatGPT, ChatGPT Work and Dots, reconstructs supported interactive charts in HTML, and can now generate a searchable PDF directly. You can also take a long conversation apart in an orderly fashion and carry it into a new one.

*The figures are made up. The two slider demos use the same rendering code as the HTML export. If JavaScript is off, you'll see screenshots instead.*

## One coffee shop, two kinds of chart

Here's a question you might reasonably ask if you ran a coffee shop: are we selling enough coffee before nine to justify opening earlier?

In this ChatGPT Work example, Tuesday's sales went from 24 cups to 38. Friday was busier, but Tuesday had the largest increase. In the exported HTML, open **Chart data** under the graph to check the numbers yourself.

{% include blog_diagram.html
   src="/assets/images/projects/extract-chat/coffee-weekdays.webp"
   alt="Grouped bar chart comparing weekday cups sold before nine this week and last week, with a Chart data control."
   caption="Extract Chat rebuilt this chart from the saved data. Tuesday gained 14 cups. Friday gained six." %}

Now look at the same business from a different angle. In this Claude example I want to know which drinks brought in at least $20 on Tuesday morning.

Move **Minimum revenue** to **$20**. Espresso brought in $18, so its bar disappears. Take it up to **$75** and see who's still in business. **Reset** brings all six drinks back.

{% include extract-chat-demo.html chart="revenue"
   src="/assets/images/projects/extract-chat/coffee-slider.webp"
   alt="Claude revenue chart with Minimum revenue set to $20. Five of six drinks remain, with Latte at $84." %}

Those examples take different routes to the same result. Extract Chat reads the series in supported ChatGPT Work bar and line charts. For recognizable Claude widgets, it uses the captured data and controls to build a local preview. It doesn't just turn loose whatever JavaScript happens to be in a downloaded conversation.

That distinction matters. You can work with these charts in the saved HTML without reopening the original chat. It doesn't mean every widget will work, or that a map with saved coordinates will magically acquire a street map that wasn't in the archive.

## Where did I put that spreadsheet?

In a short conversation, you can usually remember which reply had the file. In a long one, you can spend more time looking for the spreadsheet than you did making it.

Captured attachments now sit **below the message they belong to**. You can spot the image you uploaded, then see what came back. Select an image or a PDF first-page preview to enlarge it, zoom in, pan around and return to the same spot in the conversation. For the complete PDF, open the original in another tab.

There's a small change here that makes a considerable difference if you work with data. A wide CSV can scroll within the reply. For a supported tab-separated file, choose **View table** to open a local reader with fixed column headings. A timestamp belongs on one line. I don't particularly care to read one digit at a time down the page.

The transcript also keeps the original turn ID and full timestamp. When something looks odd, I can go straight back to the corresponding message in the JSON. The recorded model appears beside the assistant's name, and a conversation default is labeled as such.

At the top of the HTML, shortcuts take you to the first chart, illustration or other supported item in that conversation. Select **Include conversation index** when you convert it if you'd also like to jump to individual turns. And if you don't share my taste in colors, you can still supply your own CSS under **Advanced options**.

If a source is cited three times, follow the citation down to **References** and use the return link for the mention you were reading. And if ChatGPT included a reference to an earlier conversation, you may be able to open the original chat from that link while signed in. That's an online link, not a second conversation smuggled into your archive.

## "Actually, I just want a PDF."

Fair enough. You don't have to generate an HTML file, open Safari and go through the Print dialog anymore.

{% include blog_diagram.html
   src="/assets/images/projects/extract-chat/pdf-only.webp"
   alt="Extract Chat Output panel with PDF selected, Markdown and HTML unchecked, and Open PDF in Preview enabled."
   caption="PDF by itself, with the conversation index included. Open PDF in Preview is selected under After extraction." %}

Add the conversation to Extract Chat, check **PDF**, leave **Markdown** and **HTML** unchecked, and select **Open PDF in Preview**. Click **Extract**. That's it.

The three formats are independent. When I'm keeping a conversation for myself, I like HTML for the charts and Markdown for the next chat. If I'm sending somebody a copy to read, I can make a PDF at the same time. A PDF is searchable and printable, but the sliders stay in the HTML.

For a batch, select **Save and open one HTML results index in the default browser**. You get one page with links to the selected outputs for each conversation. The HTML transcripts link back to the index. I used that feature repeatedly while checking these exports, and I don't miss hunting through Finder for the next file.

One caution before sharing: the Mac app keeps the source JSON and captured files in the result folder even when you select only PDF. If you mean to send the PDF, send the PDF, not the whole folder.

## Take the work from Claude to ChatGPT, or back again

Back to the coffee shop. Suppose we've agreed that Sunday hours aren't changing. I'd like to give another model the weekday figures and see what it makes of them. I'd also like to find out whether it understood what we'd already decided *before* it starts drawing up a new schedule.

1. **Save the original conversation.** [Get LogGPT 1.5.0 on the App Store](https://apps.apple.com/us/app/loggpt/id6743342693), then [export the open Claude or ChatGPT conversation in Safari](/projects/LogGPT/2026/12/17/carry-an-ai-conversation-into-a-new-chat/). Basic JSON is enough for a text handoff. Use Plus if you also want to collect the available files in a single `.lgpt` archive.
2. **Prepare the handoff on your Mac.** Open the export in Extract Chat, select **Markdown** and enable **Create continuity chunks for a new conversation**. For this example, choose **Conversation only**. You can also select HTML or PDF for yourself.
3. **Review what you're about to send.** Read `context-move-instructions.md` and check the numbered Markdown parts for anything private. Start a new chat in the other service. Give it the instructions and the first batch, then follow the upload plan in order. Wait for each acknowledgement before sending the next batch.
4. **Supply the actual data.** A reference to a file on your Mac doesn't upload it. Attach the CSV or spreadsheet separately if you want the new model to check the figures.

### What goes into the new chat?

When Extract Chat creates the numbered Markdown files, it also writes **`context-move-instructions.md`** in the same chunks folder. I don't have to write a prompt explaining how to put the conversation back together.

The coffee shop conversation ordinarily fits in one file. To show you what happens with a longer chat, I turned the size limit down to 5,600 bytes and set **Files per upload batch** to three. That gave me five parts. Here are two excerpts from the instructions Extract Chat generated:

> **Upload plan**
>
> - Batch 1 of 2: `coffee-part-001-of-005.md` through `coffee-part-003-of-005.md` (3 files)
> - Batch 2 of 2: `coffee-part-004-of-005.md` through `coffee-part-005-of-005.md` (2 files)

> **Required acknowledgements**
>
> After every non-final batch, reply only: **"Received. Ready for next batch."**
>
> After batch 2 of 2, reply only: **"All 5 chunks received. Context reconstructed and ready to continue."**

I give the new chat the instructions along with parts 1, 2 and 3. When it asks for the next batch, I send 4 and 5. The instructions also tell it to flag a missing file by name and to treat any overlap as something it's already read.

The acknowledgement tells me when to ask my first question. Whether it picked up where we left off is something I can check:

> Before you recommend anything, how many cups did we sell before nine on Tuesday? Which day's hours did we agree to leave alone? What do we still need to decide?

I'm looking for **38 cups**, **leave Sunday alone** and **whether to open earlier on weekdays**. If I get those three things back, we have a useful place to start. If I don't, I'd rather straighten that out now than after I've got a new staffing schedule.

The return trip works the same way. Save the second conversation and make a fresh set of chunks for the first service. You're carrying over the record of the discussion, not copying a model's private memory or synchronizing two accounts.

That's why I wanted all three formats. I can give my manager the PDF, go back and play with the graph myself, and pick up the discussion tomorrow in whichever chat I choose.

Extract Chat is still [open source on GitHub](https://github.com/unixwzrd/extract-chat). If you work from a terminal, the Python command-line tool runs on Linux as well as macOS. Direct PDF export is a feature of the Mac app.

[Extract Chat for Mac](/projects/extract-chat/) · [Earlier Mac walkthrough (1.0)](/projects/extract-chat/macos/) · [LogGPT and LogGPT Plus](/projects/LogGPT/)





