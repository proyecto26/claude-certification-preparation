# Citations

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/citations · 4 min

### Video: Citations

Now that we've got a simple example of Claude's PDF reading ability, let me show you one additional feature that's going to give you a better understanding of why giving Claude a PDF is really useful.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: notebook `003_pdf.ipynb`, the cell from the previous video before any change. It is the page block under "Enabling Citations" below without the `"citations"` line, and with these two lines different)*

```python
        {"text": "Summarize this document in one sentence"},
```

```python
response["text"]
```

You see, a common problem around consuming information from a PDF is that users often have to take it on faith that the model is correctly interpreting the contents of the document. Now, Claude has a feature known as Citations that directly addresses this issue, so let me show you how it works. We're going to first go through just a little bit of setup.

So the first thing I want to do is open up our earth.pdf document again. I'm going to go down to the very bottom page, and the last page here you'll notice is all about the formation of the earth. So the formation of the earth itself and its atmosphere.

<!-- diagram from video at 00:35 -->
*(on screen at 00:35: preview window of `earth.pdf`, "Page 4 of 4", sections "Formation" and "After formation"; the visible start of "After formation", which the citations later point to)*

```text
After formation
Earth's atmosphere and oceans were formed by volcanic activity and outgassing.[43] Water vapor from
these sources condensed into the oceans, augmented by water and ice from asteroids, protoplanets,
and comets.[44] Sufficient water to fill the oceans may have been on Earth since it formed.[45] In this
model, atmospheric greenhouse gases kept the oceans from freezing when the newly forming Sun had
only 70% of its current luminosity.[46] By 3.5 Ga, Earth's magnetic field was established, which helped
prevent the atmosphere from being stripped away by the solar wind.[47]
```

Next, I'm going to go back over to my editor.

I'm going to update the text on sending off to Claude. I'm going to change my query to how were earth's atmosphere and oceans formed. Then on the document dictionary, I'm going to add in an additional field of citations, enabled, true. And finally, down at the very bottom, rather than just printing out the response text, I'm going to print out the entire response.

<!-- diagram from video at 01:06 -->
*(on screen at 01:06: the finished cell, same code as the page block under "Enabling Citations" below, followed by one more line that prints the whole response)*

```python
response
```

I'm going to run this, and let's see what we get back. The response we get back is going to have many different parts inside of it. The first part that we see is one that we've seen many times before. It is a text part that contains plain text.

But after that, we get a part that we haven't seen previously, called citations content.

<!-- diagram from video at 01:20 -->
*(on screen at 01:20: output of the cell, [8] ran in 8.8s; the output is cut off at the bottom of the screen)*

```python
{'parts': [{'text': 'According to the document, '},
  {'citationsContent': {'content': [{'text': "Earth's atmosphere and oceans were formed by volcanic activity and outgassing."}],
    'citations': [{'title': 'earth',
      'sourceContent': [{'text': "[42]\r\nEarth's atmosphere and oceans were formed by volcanic activity and outgassing.\r\n"}],
      'location': {'documentPage': {'documentIndex': 0,
        'start': 4,
        'end': 5}}}]}},
  {'text': ' More specifically, '},
  {'citationsContent': {'content': [{'text': 'water vapor from these sources condensed into the oceans, augmented by water and ice from asteroids, protoplanets, and comets.'}],
    'citations': [{'title': 'earth',
      'sourceContent': [{'text': '[43] Water vapor from\r\nthese sources condensed into the oceans, augmented by water and ice from asteroids, protoplanets,\r\nand comets.\r\n'}],
      'location': {'documentPage': {'documentIndex': 0,
```

Let me help you understand what this new part is all about. The best way to understand this is to look at a quick demonstration. So I took that response you saw inside my editor just a moment ago, and I reformatted it using Claude into this nicely formatted document.

<!-- diagram from video at 01:30 -->
*(on screen at 01:30: browser tab "Claude", the response shown as a formatted document; the bracketed numbers are small blue superscript citation links)*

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

All the plain text you see in here is all coming from the different text parts inside the response I just got back. But in addition, you'll notice I also have little numbers scattered throughout. These are serving as citations, and they are represented inside the response by those citation parts we just saw. If I mouse over one, I'll get some information about why Claude decided to make this statement.

So specifically, why it decided to say that statement right there. In short, Claude is citing a source and telling us exactly where from the source PDF it is pulling the information that is supporting that statement. So in this case, Claude is saying that it looked into the earth.pdf file, and on page 4 in particular, it found some text to support this statement.

<!-- diagram from video at 02:13 -->
*(on screen at 02:13: the mouse is over citation [1]; the sentence "Earth's atmosphere and oceans were formed by volcanic activity and outgassing." is highlighted and this tooltip card appears next to it)*

```text
earth.pdf
Pages 4-5
"Earth's atmosphere and oceans were formed by volcanic activity and outgassing."
```

We have many different citations inside of this example.

So in my case, I got 7 in total. The reason that this citations feature is so useful is that it gives your users confidence in the answers that Claude is generating. If a user wants to, they can go back to the source PDF and verify the information that led Claude to making particular statements.

### Lesson notes

Download `earth.zip` from the Downloads section at the end of this lesson, unzip it, and put `earth.pdf` in the same folder as your code. The PDF is an excerpt from the Wikipedia article [Earth](https://en.wikipedia.org/wiki/Earth), by Wikipedia contributors, shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

When working with PDFs in Claude, one of the biggest challenges is trust. Users often have to take it on faith that the AI is correctly interpreting the document contents. Claude's citations feature directly addresses this problem by showing exactly where information comes from in your source documents.

### Enabling Citations

To enable citations in your PDF processing, you need to add a single parameter to your document configuration:

```python
with open("./earth.pdf", "rb") as f:
    file_bytes = f.read()

messages = []

add_user_message(
    messages,
    [
        {
            "document": {
                "format": "pdf",
                "name": "earth",
                "source": {"bytes": file_bytes},
                "citations": {"enabled": True}
            }
        },
        {"text": "How were Earth's atmosphere and oceans formed?"},
    ]
)

response = chat(messages)
```

The key addition is `"citations": {"enabled": True}` in the document dictionary. This tells Claude to track where it finds information and include citation data in its response.

### Understanding Citation Responses

When citations are enabled, Claude's response structure changes significantly. Instead of just returning text, you get multiple parts:

- **Text parts** - The regular response content you're familiar with
- **Citations content parts** - New structured data that maps statements back to source locations

The citations content includes detailed information about where Claude found supporting evidence for each statement, including the specific document, page numbers, and even the exact text that influenced its response.

### Why Citations Matter

Citations provide several key benefits for PDF-based applications:

- **Verification** - Users can check Claude's work by going back to the source
- **Confidence** - Knowing where information comes from builds trust in AI responses
- **Transparency** - The AI's reasoning process becomes visible and auditable
- **Accuracy** - Citations encourage more careful information extraction

This feature is particularly valuable in professional, academic, or research contexts where accuracy and source attribution are critical. Instead of treating Claude as a black box, citations turn it into a transparent research assistant that shows its work.

### Downloads

- Sample PDF (earth.zip)Contains earth.pdf, four pages from the Wikipedia article Earth (CC BY-SA 4.0).[Download](https://academy.claude.com/assets/v1/earth-cy92tvmb.zip)
