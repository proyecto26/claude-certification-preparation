# Citations

> Source: https://academy.claude.com/courses/building-with-the-claude-api/citations · 7 min

### Video: Citations

In the PDF file that we were just working with, I'm going to scroll down to the very bottom page.

<!-- visual at 00:00 skipped: preview of `earth.pdf` page 1 in a macOS Preview window over the notebook, same view as the page image under "Why Citations Matter" below -->

And down here at the bottom, you'll notice that it mentions that Earth's atmosphere and oceans were formed by volcanic activity and outgassing. Now, as a little exercise, I want to try to ask Claude a very simple question. I want to ask it how Earth's atmospheres and oceans were formed.

<!-- diagram from video at 00:25 -->
*(on screen at 00:25: `earth.pdf` in Preview, "Page 4 of 4", section "After formation"; the words "Earth's atmosphere and oceans were formed" are selected with the mouse. First paragraph of the section, with the reference numbers of the article)*

```text
After formation

Earth's atmosphere and oceans were formed by volcanic activity and outgassing.[43] Water vapor from
these sources condensed into the oceans, augmented by water and ice from asteroids, protoplanets,
and comets.[44] Sufficient water to fill the oceans may have been on Earth since it formed.[45] In this
model, atmospheric greenhouse gases kept the oceans from freezing when the newly forming Sun had
only 70% of its current luminosity.[46] By 3.5 Ga, Earth's magnetic field was established, which helped
prevent the atmosphere from being stripped away by the solar wind.[47]
```

And I would probably expect to see some kind of answer that says something like volcanic activity and outgassing. So I'm going to copy this right here and put it into my prompt and ask Claude, how were Earth's atmosphere and oceans formed? Now, I'm going to run this really quick. And for me, at least, I'll notice that in the very first sentence here, I'm given a very appropriate answer.

I am told that these were formed by volcanic activity and outgassing.

<!-- diagram from video at 00:40 -->
*(on screen at 00:40: output of the cell, run number `[7]`, 6.4s; the first sentence of the answer is selected with the mouse; the output continues below the visible area)*

```text
Message(id='msg_012p2f7TFhAaJNLg4wu1how7', content=[TextBlock(citations=None, text="According
to the document, Earth's atmosphere and oceans were formed by volcanic activity and
outgassing. Water vapor from these sources condensed into the oceans, and this water was
augmented by additional water and ice from asteroids, protoplanets, and comets. The document
mentions that sufficient water to fill the oceans may have been on Earth since it
formed.\n\nThe atmosphere's greenhouse gases played an important role in early Earth by
keeping the oceans from freezing when the newly forming Sun had only 70% of its current
luminosity. By 3.5 billion years ago, Earth's magnetic field was established, which helped
prevent the atmosphere from being stripped away by the solar wind.\n\nThe atmosphere's current
composition includes primarily nitrogen (78.08%) and oxygen (20.95%), with variable water
vapor (≤1%), along with smaller amounts of other gases like argon, carbon dioxide, neon,
helium, methane, krypton, and hydrogen.", type='text')], model='claude-3-7-sonnet-latest',
role='assistant', stop_reason='end_turn', stop_sequence=None, type='message',
usage=Usage(cache_creation_input_tokens=0, cache_read_input_tokens=0, input_tokens=9628,
```

So that's really exactly what I would expect. But I want you to imagine getting this answer from the perspective of a user. When a user sees this generated text, they might think that it's just Claude speaking directly from memory here.

And the user might not really understand that we are actually citing some kind of source here. In this case, the source is not perfect. It is Wikipedia, but at least it is something. So what would be really fantastic is if there was some kind of way to somehow inform the user or tell them how we are getting this information.

Luckily, Claude has access to a feature called citations. Citations allow Claude to refer to some outside source of information directly and say that it got its answer by looking at some other document or some other source of text. Now, let me show you how citations work, because once you see it in action, I think you'll have a really good idea of what's going on. I'm going to scroll up to our prompt right here, and I'm going to make a little modification to the first block that we're putting into this message.

Right after the source field, I'm going to add in a title of earth.pdf, because that is the name of the PDF file that we are opening. And a citations field that will be a dictionary with enabled true, like so.

<!-- diagram from video at 01:50 -->
*(on screen at 01:50: the cell with the two new fields; the first block of the message is the same code as the page block "Enabling Citations" below, and the second block now holds the question)*

```python
        {"type": "text", "text": "How were Earth's atmosphere and oceans formed?"},
```

Now I'm going to send off this request again, and let's see what we get back now. Now we're going to see that our response is much more complicated than it was previously.

Our content field right here is a list that has some text blocks. And some of these text block things have a citations list with something called a citation page location.

<!-- diagram from video at 02:05 -->
*(on screen at 02:05: output of the cell, run number `[8]`, 6.9s; the word "citations" is selected with the mouse; the output continues below the visible area)*

```text
Message(id='msg_01E7zYnkYhyoAWTYvCYCCDbM', content=[TextBlock(citations=None, text="Earth's
atmosphere and oceans were formed through a combination of geological processes. \n\n",
type='text'), TextBlock(citations=[CitationPageLocation(cited_text="[42]\r\nEarth's atmosphere
and oceans were formed by volcanic activity and outgassing.\r\n", document_index=0,
document_title='earth.pdf', end_page_number=5, start_page_number=4, type='page_location')],
text="Earth's atmosphere and oceans were formed by volcanic activity and outgassing.",
type='text'), TextBlock(citations=None, text=' ', type='text'), TextBlock(citations=
[CitationPageLocation(cited_text='[43] Water vapor from\r\nthese sources condensed into the
oceans, augmented by water and ice from asteroids, protoplanets,\r\nand comets.\r\n',
document_index=0, document_title='earth.pdf', end_page_number=5, start_page_number=4,
type='page_location')], text='Water vapor from these sources condensed into the oceans,
augmented by water and ice from asteroids, protoplanets, and comets.', type='text'),
TextBlock(citations=None, text=' ', type='text'), TextBlock(citations=
[CitationPageLocation(cited_text='[44] Sufficient water to fill the oceans may have been on
Earth since it formed.', document_index=0, document_title='earth.pdf', end_page_number=5,
```

So let's focus on exactly what a citation page location is for just a moment. I'll show you a diagram.

<!-- diagram from video at 02:14 -->
*(on screen at 02:14: slide "Citation Structure", a table with the columns "Example" and "Purpose")*

| | Example | Purpose |
| --- | --- | --- |
| **cited_text** | Earth's atmosphere and oceans were formed by volcanic activity and outgassing. | Text that Claude is citing from the provided document |
| **document_index** | 0 | If multiple documents are provided, this will tell you which document Claude is citing from |
| **document_title** | ‘earth.pdf’ | Title of the document that Claude is citing from |
| **start_page_number** | 4 | Starting page of the cited text |
| **end_page_number** | 5 | Ending page of the cited text |

A citation page location is Claude's way of telling us exactly where it got some fact or some piece of information from. So in our case, we got back a structure that has a cited text, document index, document title, start page, and end page. The cited text is the text out of the source document, in our case, earth.pdf, that is somehow supporting Claude's statement. The document index and the document title tell us exactly where this statement was made, and the start and end page tell us exactly where inside of that document that statement was made.

Now, the real intent behind giving you these citations is to allow you to build up a user interface that looks something like this, out of Claude's answer. So I took the response that we just got out of Claude, I fed it back into Claude, and asked it to render that entire response in a nicely formatted document, and give me some pop-ups to represent all the different citations.

<!-- diagram from video at 02:51 -->
*(on screen at 02:51: a browser tab "Claude" with an artifact page that renders the answer as a document; each cited sentence ends with a blue numbered marker)*

```text
Earth's atmosphere and oceans were formed through a combination of natural
processes following Earth's formation.

Earth's atmosphere and oceans were formed by volcanic activity and outgassing.[1]
Water vapor from these sources condensed into the oceans, augmented by water and
ice from asteroids, protoplanets, and comets.[2]

Sufficient water to fill the oceans may have been on Earth since it formed.[3] In this
model, atmospheric greenhouse gases kept the oceans from freezing when the newly
forming Sun had only 70% of its current luminosity.[4]

By 3.5 billion years ago, Earth's magnetic field was established, which helped prevent
the atmosphere from being stripped away by the solar wind.[5] This magnetic field
protection was crucial for maintaining the atmosphere that had developed.

The atmosphere that formed has a composition of primarily nitrogen and oxygen.[6]
Water vapor is widely present in the atmosphere, forming clouds that cover most of
the planet.[7] These elements combined to create the conditions necessary for life to
develop on Earth.
```

So now, if I mouse over the 1, or the 2, or the 3, I'll see a nicely formatted pop-up appear. This pop-up contains all the information out of that citation page location object.

<!-- diagram from video at 03:12 -->
*(on screen at 03:12: the mouse is over marker [1] and a pop-up appears next to it, covering part of the text)*

```text
earth.pdf
Pages 4-5
"Earth's atmosphere and oceans
were formed by volcanic activity
and outgassing."
```

It is meant to inform the user that Claude's response here, specifically this sentence really, is being informed by some outside document.

So in this case, this sentence is coming from earth.pdf, specifically some text on pages 4 to 5, and the actual text that we're citing is earth's atmosphere was, etc., etc. So this entire citations feature allows you to build up interfaces like this, where a user can be assured that the information being presented by Claude is coming from some actual outside source.

The user can then go and refer to that source, and make sure that Claude is correctly interpreting the information inside that outside document. This citations feature is not restricted to only being used with PDF documents. You can also use it with plain text as well.

So as a very quick example, in the cell right above, I manually copy-pasted in some text out of the PDF document, and I send it to a variable of article text.

<!-- diagram from video at 04:03 -->
*(on screen at 04:03: the cell above the request, under a collapsed cell "# Fire risk assessment prompt"; the name `article_text` is selected; the string continues below the visible area)*

```python
article_text = """
Earth is the third planet from the Sun and the only
astronomical object known to harbor life. This is
enabled by Earth being an ocean world, the only one in
the Solar System sustaining liquid surface water. Almost
all of Earth's water is contained in its global ocean,
covering 70.8% of Earth's crust. The remaining 29.2% of
Earth's crust is land, most of which is located in the
form of continental landmasses within Earth's land
hemisphere. Most of Earth's land is at least somewhat
humid and covered by vegetation, while large sheets of
ice at Earth's polar deserts retain more water than
Earth's groundwater, lakes, rivers, and atmospheric
water combined. Earth's crust consists of slowly moving
tectonic plates, which interact to produce mountain
ranges, volcanoes, and earthquakes. Earth has a liquid
```

Now I can go back down to where I'm making my request down here, and I'm going to make a big update to this block.

I'm going to leave the type of document. I'm going to leave the source, but I'm going to change the type to be text. I'm going to change the media type to be text slash plain, and then the data to be article. So that is the text.

That was, oh, sorry, it's article text. There we go. So that's the text that I assigned to that variable up there. I'm then going to change the title to, how about, something like earth article, since it's not really directly a PDF file anymore.

And then I can leave the enabled true with citations in there.

<!-- diagram from video at 04:40 -->
*(on screen at 04:40: the edited cell; the document block is the same code as the page block "Citations with Plain Text" below, except for the title line, and the question block is unchanged)*

```python
            "title": "Earth Article",
```

So now if I run this again and take a look at the response, we will see that instead of a citation page location, now we get a citation char location.

<!-- diagram from video at 04:50 -->
*(on screen at 04:50: output of the cell, run number `[10]`, 8.3s; the name "CitationCharLocation" is selected with the mouse; the output continues below the visible area)*

```text
Message(id='msg_01D5JmGrKi71KTkPW98jteGk', content=[TextBlock(citations=None, text="Based on
the document, I can provide information about the formation of Earth's atmosphere and
oceans.\n\n", type='text'), TextBlock(citations=[CitationCharLocation(cited_text="[42]\nAfter
formation\nEarth's atmosphere and oceans were formed by volcanic activity and outgassing.\n",
document_index=0, document_title='Earth Article', end_char_index=9977, start_char_index=9877,
type='char_location')], text="Earth's atmosphere and oceans were formed by volcanic activity
and outgassing.", type='text'), TextBlock(citations=None, text=' ', type='text'),
TextBlock(citations=[CitationCharLocation(cited_text='[43] Water vapor from\nthese sources
condensed into the oceans, augmented by water and ice from asteroids, protoplanets,\nand
comets.\n', document_index=0, document_title='Earth Article', end_char_index=10109,
start_char_index=9977, type='char_location')], text='Water vapor from these sources condensed
into the oceans, and this was supplemented by water and ice from asteroids, protoplanets, and
comets.', type='text'), TextBlock(citations=None, text='\n\n', type='text'),
TextBlock(citations=[CitationCharLocation(cited_text='[44] Sufficient water to fill the oceans
```

So this is going to give us a position inside of that big block of text that Claude is citing from.

We can now use this to build up a very similar interface to the one I just showed you inside the browser. So again, you can cite from plain text or PDF documents. Either way, I really recommend you make use of the citations feature anytime that it's critical to make sure that users can somehow investigate how Claude is building up its response and ensure that Claude is drawing information from some source document, either a PDF or plain text.

### Lesson notes

Download `earth.zip` from the Downloads section at the end of this lesson, unzip it, and put `earth.pdf` in the same folder as your code. The PDF is an excerpt from the Wikipedia article [Earth](https://en.wikipedia.org/wiki/Earth), by Wikipedia contributors, shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

When Claude answers questions based on documents you provide, users might assume it's just drawing from its training data. But what if Claude could show exactly where it found specific information? That's where citations come in - a powerful feature that lets Claude reference specific parts of your source documents and show users exactly where each piece of information comes from.

### Why Citations Matter

Imagine asking Claude about how Earth's atmosphere formed and getting a detailed answer. Without citations, users have no way to verify the information or understand that Claude is actually referencing a specific document you provided. Citations solve this transparency problem by creating a clear trail from Claude's response back to your source material.

![The source document earth.pdf, page 1 of 4, showing the Wikipedia article on Earth, open over the notebook code.](images/acd587075d92.jpg)

### Enabling Citations

To enable citations, you need to modify your document message structure. Add two new fields to your document block:

```python
{
    "type": "document",
    "source": {
        "type": "base64",
        "media_type": "application/pdf",
        "data": file_bytes,
    },
    "title": "earth.pdf",
    "citations": { "enabled": True }
}
```

The `title` field gives your document a readable name, while `citations: {"enabled": True}` tells Claude to track where it finds information.

### Understanding Citation Structure

When citations are enabled, Claude's response becomes more complex. Instead of simple text, you get structured data that includes citation information for each claim.

![Example citation values: a cited_text sentence about Earth's atmosphere, document_index 0, title earth.pdf, pages 4 to 5.](images/8c3469eb501a.jpg)

Each citation contains several key pieces of information:

- **cited_text** - The exact text from your document that supports Claude's statement
- **document_index** - Which document Claude is referencing (useful when you provide multiple documents)
- **document_title** - The title you assigned to the document
- **start_page_number** - Where the cited text begins
- **end_page_number** - Where the cited text ends

![Example values for the citation fields above: a sentence about volcanic activity, document index 0, earth.pdf, pages 4 to 5.](images/2b7dd19d40b5.jpg)

### Building User Interfaces with Citations

The real power of citations comes from building user interfaces that make this information accessible. You can create interactive elements where users can hover over citation markers to see exactly where information came from.

![A page of text on how Earth's atmosphere and oceans formed, with blue citation markers numbered 1 to 7 after claims.](images/cf4ccf4c2940.jpg)

This creates a transparent experience where users can:

- See that Claude's answers are grounded in actual source material
- Verify the information by checking the original document
- Understand the context around each cited piece of information

### Citations with Plain Text

Citations aren't limited to PDF documents. You can also use them with plain text sources. When working with text, modify your document structure like this:

```python
{
    "type": "document", 
    "source": {
        "type": "text",
        "media_type": "text/plain",
        "data": article_text,
    },
    "title": "earth_article",
    "citations": { "enabled": True }
}
```

With plain text sources, instead of page numbers, you'll get character positions that pinpoint exactly where in the text Claude found each piece of information.

### When to Use Citations

Citations are particularly valuable when:

- Users need to verify information for accuracy
- You're working with authoritative documents that users should be able to reference
- Transparency about information sources is critical for your application
- Users might want to explore the broader context around specific facts

By implementing citations, you transform Claude from a "black box" that provides answers into a transparent research assistant that shows its work. This builds user trust and enables them to dive deeper into your source materials when needed.

### Downloads

- Sample PDF (earth.zip)Contains earth.pdf, four pages from the Wikipedia article Earth (CC BY-SA 4.0).[Download](https://academy.claude.com/assets/v1/earth-cy92tvmb.zip)
