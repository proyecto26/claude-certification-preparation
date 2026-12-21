# PDF support

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/pdf-support · 6 min

### Video: PDF support

Besides reading images, Claude can also very easily read the contents of a PDF document as well. Let me show you a quick example of this.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: notebook `003_pdf.ipynb` in VS Code, below the collapsed cells "# Helper functions" and "# Fire risk assessment prompt"; the cell left over from the images lesson, before any change)*

```python
with open("./images/prop3.png", "rb") as f:
    image_bytes = f.read()

messages = []

add_user_message(
    messages,
    [
        {"image": {"format": "png", "source": {"bytes": image_bytes}}},
        {"text": prompt},
    ],
)

response = chat(messages)

response["text"]
```

First, attached to this lecture, you'll find a PDF file named earth.pdf. This is a printout of the first three pages of the Wikipedia article on Earth, so it just has a couple of different facts around Earth and our entire planet and whatnot.

<!-- visual at 00:15 skipped: preview window of earth.pdf (Wikipedia article "Earth" with the Blue Marble photo) over the editor -->

Make sure you download this attachment and put it in the same directory as your notebook. So if my notebook is inside of this directory right here, I should see earth.pdf right next to it.

<!-- diagram from video at 00:26 -->
*(on screen at 00:26: VS Code Explorer, folder `10` expanded; long file names are cut off by the panel)*

```text
> 05
> 06
> 07
> 08
> 09
v 10
    > images
    001_thinking_completed.ip...
    001_thinking.ipynb
    002_images_completed.ipy...
    002_images.ipynb
    003_caching_completed.ip...
    003_caching.ipynb
    003_pdf.ipynb
    earth.pdf
> 11
> 12
```

Then, to read the contents of that PDF and chat with it, all we have to do is change a couple of different properties in this exact same code that we have right here.

So first, rather than opening up that image, I'm going to instead open up .slash earth.pdf. Then, just to kind of do things right here, we shouldn't really call this image bytes anymore. I'm going to rename it to be file bytes.

<!-- visual at 00:54 skipped: code illustration, same code as the page block "with open("./earth.pdf", "rb") as f:" below -->

And I'll make sure that I update the name down here as well.

Now, here's the only tricky part. We need to make a couple of updates to this structure right here, specifically the image part. So I'm going to first change image to document. I'm going to change the format to PDF.

And then, right after the format PDF, I'm going to add in another key value pair with a name of earth. So the idea here is that this is supposed to be the name of the file that you are attaching, but without any extension. So there should not be a earth.pdf. It's just earth by itself.

Then we can update our prompt. I'm going to put in a hard-coded string right here. I'll ask Claude to summarize this document in one sentence.

<!-- visual at 01:39 skipped: code illustration, same code as the page block "add_user_message(" below (document block with format pdf, name earth, and the hard-coded prompt) -->

Then I'm going to run this and we'll see what we get.

<!-- diagram from video at 01:54 -->
*(on screen at 01:54: output of the cell, which ends with `response = chat(messages)` and `response["text"]`; cell [12] ran in 3.8s)*

```text
"Earth is the third planet from the Sun and the only known astronomical object that harbors life, featuring liquid
surface water covering 70.8% of its crust, a dynamic atmosphere primarily composed of nitrogen and oxygen, and a
4.5 billion-year history during which life evolved and spread globally while humans have recently emerged to
significantly impact the planet's climate and biosphere."
```

All right. So clearly Claude was able to read that PDF, take a look at all the content inside of it, and give us some reasonable response. Reading the contents of a PDF can be incredibly useful, especially when you combine it with another feature that we'll take a look at in just a moment called citations.

### Lesson notes

Download `earth.zip` from the Downloads section at the end of this lesson, unzip it, and put `earth.pdf` in the same folder as your code. The PDF is an excerpt from the Wikipedia article [Earth](https://en.wikipedia.org/wiki/Earth), by Wikipedia contributors, shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Claude can read and analyze PDF documents just as easily as it handles images. This capability opens up powerful possibilities for document analysis, summarization, and question-answering workflows.

### Setting Up PDF Processing

To work with PDFs, you'll need to make a few key changes to the standard message structure. The process is similar to image handling, but with some important differences in the document specification.

First, read your PDF file as binary data:

```python
with open("./earth.pdf", "rb") as f:
    file_bytes = f.read()
```

### Document Message Structure

The message structure for PDFs differs from images in several ways. Instead of an "image" object, you'll use a "document" object with these required fields:

```python
add_user_message(
    messages,
    [
        {"document": {"format": "pdf", "name": "earth", "source": {"bytes": file_bytes}}},
        {"text": "Summarize this document in one sentence"},
    ],
)
```

Key points about the document structure:

- Use `"document"` instead of `"image"`
- Set `"format": "pdf"`
- Include a `"name"` field with the filename without extension
- The `"source"` contains the file bytes

When you run this code, Claude analyzes the entire PDF content and provides a comprehensive response. In this case, it successfully summarized the Earth Wikipedia article, demonstrating its ability to process multi-page documents with complex layouts, images, and structured information.

### What Claude Can Do with PDFs

Claude can handle various PDF processing tasks:

- Extract and summarize key information
- Answer specific questions about document content
- Analyze document structure and formatting
- Process multi-page documents efficiently
- Work with PDFs containing both text and images

The PDF processing capability becomes even more powerful when combined with other features like citations, which allow Claude to reference specific parts of the document in its responses. This makes it particularly useful for research, document analysis, and content extraction workflows.

### Downloads

- Sample PDF (earth.zip)Contains earth.pdf, four pages from the Wikipedia article Earth (CC BY-SA 4.0).[Download](https://academy.claude.com/assets/v1/earth-cy92tvmb.zip)
