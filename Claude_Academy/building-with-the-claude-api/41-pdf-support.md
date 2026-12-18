# PDF support

> Source: https://academy.claude.com/courses/building-with-the-claude-api/pdf-support · 4 min

### Video: PDF support

Besides images, Claude can also read content directly out of a PDF file. I'm going to show you how you do that in this video.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: notebook `002_images.ipynb`, the cell from the previous lesson that reads an image; it has the same shape as the page block "Setting Up PDF Processing" below, and these are the lines that still differ from it)*

```python
with open("images/prop7.png", "rb") as f:
    image_bytes = base64.standard_b64encode(f.read()).decode("utf-8")
            "type": "image",
                "media_type": "image/png",
                "data": image_bytes,
        {"type": "text", "text": prompt},
```

Attached to this video, you will find a document called earth.pdf. If you open it up, you'll see that it's just a couple of pages out of the Wikipedia article on earth.

<!-- visual at 00:08 skipped: preview of `earth.pdf` in a macOS Preview window over the notebook (three page thumbnails, page 1 with the Wikipedia header, the title "Earth" and the photo "The Blue Marble, Apollo 17, December 1972"), same view as the page image at the end of the lesson notes -->

So make sure you download this PDF file and place it inside the same directory as your notebook. To read a PDF file, we use almost the exact same code that we use for reading an image and feeding the image into Claude.

So I'm going to find where we are currently opening up an image right here, and I'm going to change it to earth.pdf. I'm going to rename this variable from image bytes to, how about file bytes, because no longer are we reading an image. I'm going to make sure I update the variable down here as well. I'm going to change the type right here from image to document, and then the media type will go from image.png to application.pdf.

And then finally, the question that we're asking of Claude about this document, rather than feeding in our big prompt that we have in the previous cell, I'm going to ask Claude to summarize the document in one sentence.

<!-- visual at 01:07 skipped: code illustration, same code as the page block "Setting Up PDF Processing" below (the edited cell with `earth.pdf`, `file_bytes`, `"document"`, `"application/pdf"` and the new question) -->

And let's see what we get out of Claude. So I'm going to run this. And there's the summary.

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: output of the cell, run number `[4]`, 3.8s; the summary sentence is selected with the mouse)*

```text
Message(id='msg_01SdLybed5ppHQKNNQc55xK7', content=[TextBlock(citations=None, text='The
document is a Wikipedia article about Earth, the third planet from the Sun and the only known
astronomical object to harbor life, describing its physical characteristics, orbital
properties, atmosphere, geological features, and etymological background.', type='text')],
model='claude-3-7-sonnet-latest', role='assistant', stop_reason='end_turn',
stop_sequence=None, type='message', usage=Usage(cache_creation_input_tokens=0,
cache_read_input_tokens=0, input_tokens=7336, output_tokens=46, server_tool_use=None))
```

It looks like it successfully read the contents of that PDF file. Now, Claude has the ability to not only read text out of a PDF. It can also read images or charts, tables, and so on. So you should really think of Claude as being like a one-stop shop for extracting just about any kind of information out of a PDF document.

### Lesson notes

Download `earth.zip` from the Downloads section at the end of this lesson, unzip it, and put `earth.pdf` in the same folder as your code. The PDF is an excerpt from the Wikipedia article [Earth](https://en.wikipedia.org/wiki/Earth), by Wikipedia contributors, shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Claude can read and analyze PDF files directly, making it a powerful tool for document processing. This capability works similarly to image processing, but with a few key differences in how you structure your code.

### Setting Up PDF Processing

To process a PDF file with Claude, you'll use nearly identical code to what you'd use for images. The main differences are in the file type specifications and variable names for clarity.

Here's how to modify your existing image processing code for PDFs:

```python
with open("earth.pdf", "rb") as f:
    file_bytes = base64.standard_b64encode(f.read()).decode("utf-8")

messages = []

add_user_message(
    messages,
    [
        {
            "type": "document",
            "source": {
                "type": "base64",
                "media_type": "application/pdf",
                "data": file_bytes,
            },
        },
        {"type": "text", "text": "Summarize the document in one sentence"},
    ],
)

chat(messages)
```

### Key Changes from Image Processing

When adapting your image processing code for PDFs, you need to update several elements:

- Change the file extension from `.png` to `.pdf`
- Update the variable name from `image_bytes` to `file_bytes` for clarity
- Set the type to `"document"` instead of `"image"`
- Change the media type to `"application/pdf"` instead of `"image/png"`

### What Claude Can Extract from PDFs

Claude's PDF processing capabilities go beyond simple text extraction. It can analyze and understand:

- Text content throughout the document
- Images and charts embedded in the PDF
- Tables and their data relationships
- Document structure and formatting

This makes Claude essentially a one-stop solution for extracting any type of information from PDF documents, whether you need summaries, data analysis, or specific content extraction.

![earth.pdf open over the notebook code, showing page 1 of 3 of the Wikipedia article Earth with a photo of Earth.](images/6cc28f96e5c7.jpg)

The example above shows Claude successfully processing a Wikipedia article about Earth that was saved as a PDF, demonstrating how it can understand and summarize complex document content in a single sentence.

### Downloads

- Sample PDF (earth.zip)Contains earth.pdf, four pages from the Wikipedia article Earth (CC BY-SA 4.0).[Download](https://academy.claude.com/assets/v1/earth-cy92tvmb.zip)
