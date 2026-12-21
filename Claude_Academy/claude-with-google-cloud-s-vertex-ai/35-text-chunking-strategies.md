# Text chunking strategies

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/text-chunking-strategies · 10 min

### Video: Text chunking strategies

Inside of this video and the next couple of videos, we're going to start to implement our own custom RAG workflow inside of a series of different notebooks. We're going to first focus on just making the most simple, basic RAG setup we can possibly make, and then we're going to add in some additional steps over time.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "How We’ll Learn Retrieval Augmented Generation", two bullets on the left; on the right five boxes stacked next to one long downward arrow, listed here top to bottom)*

- We’ll focus on implementing a basic RAG workflow
- Once complete, we’ll add additional steps and features to increase the accuracy of our workflow

1. Basic RAG setup
2. Add a BM25 index
3. Integrate BM25 + VectorDB
4. Add Reranking support
5. Discuss Contextual Embeddings

Now, as a reminder, a typical RAG pipeline looks a little bit like this to really simplify things.

<!-- diagram from video at 00:18 -->
```mermaid
flowchart LR
    T["Break the document up into many chunks. Put chunks relevant to the user’s question in the prompt."]
    Q["User’s Question<br/>What risks does this company face?"]
    subgraph C["Chunks of Text"]
        C1["Strategy Outlook"]
        C2["Balance Sheet"]
        C3["Risk Factors"]
        C4["Auditor’s Report"]
        C5["Key Performance Indicators"]
        C6["Market Data"]
    end
    Q --> P["Answer the user's question about the financial document.<br/><br/>#lt;user_question#gt;<br/>{user_question}<br/>#lt;/user_question#gt;<br/><br/>#lt;financial_document#gt;<br/>{financial_document}<br/>#lt;/financial_document#gt;"]
    C --> P
```

We're going to take a source document, break it up into chunks of text, then whenever a user asks us a question, we're going to find some relevant chunk of text, put it into a prompt, and that's pretty much the entire thing.

So step one of this entire flow is to take a source document and break it up into chunks of text.

<!-- diagram from video at 00:33 -->
```mermaid
flowchart LR
    T["Chunk source text"]
    D["Source Document<br/>Corporation<br/>Annual Financial Report - Fiscal Year 2024"]
    subgraph C["Chunks of Text"]
        K1["Chunk #35;1"]
        K2["Chunk #35;2"]
        K3["Chunk #35;3"]
        K4["Chunk #35;4"]
        K5["Chunk #35;5"]
        K6["Chunk #35;6"]
    end
    D --> C
```

Now, believe it or not, this process of taking a document and breaking it up into separate chunks is one of the more complex steps of the entire RAG pipeline, simply because how we chunk our document up has a huge output on the quality of our RAG pipeline. And I want to give you an example right away to help you understand why that's the case.

So take a look at this source document.

<!-- diagram from video at 00:53 -->
*(on screen at 00:53: a black panel captioned "Source Document", line breaks as on the slide)*

```text
This year our company engaged in many
areas of research.

## Section 1: Medical Research

This year saw significant strides in our
understanding of XDR-47, a “bug” we have
not seen before.

## Section 2: Software Engineering

This division dedicated significant effort
to studying various infection vectors in
our distributed systems
```

It's just a couple of little lines, and it's supposed to kind of represent some kind of report from a company or something like that. And just reading through it really quickly, we can see that there's really three general areas. We have a header, we have a section about medical research, and then a section about software engineering.

<!-- diagram from video at 01:05 -->
```mermaid
flowchart LR
    H["Header"] --> A1
    M["Section about medical research"] --> A2
    E["Section about software engineering"] --> A3
    subgraph SD["Source Document"]
        A1["This year our company engaged in many areas of research."]
        A2["#35;#35; Section 1: Medical Research<br/><br/>This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before."]
        A3["#35;#35; Section 2: Software Engineering<br/><br/>This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
```

Now, there are many ways in which we could divide this thing up into separate chunks, but I'm just going to suggest one way. I'm going to say for every kind of distinct line inside this document, we're going to make a separate chunk. So we'd end up with about five separate chunks like the ones you see right here.

<!-- diagram from video at 01:18 -->
```mermaid
flowchart LR
    subgraph SD["Source Document"]
        A1["This year our company engaged in many areas of research."]
        A2["#35;#35; Section 1: Medical Research"]
        A3["This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before."]
        A4["#35;#35; Section 2: Software Engineering"]
        A5["This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
    subgraph OC["Output Chunks"]
        O1["This year our company engaged in many areas of research."]
        O2["#35;#35; Section 1: Medical Research"]
        O3["This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before."]
        O4["#35;#35; Section 2: Software Engineering"]
        O5["This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
    A1 --> O1
    A2 --> O2
    A3 --> O3
    A4 --> O4
    A5 --> O5
```

If you consider each of these different chunks now, you will notice something really interesting.

The third chunk of text right here is all about medical research. That's what this text is about. It was inside of the medical research section. But it contains the word bug.

<!-- diagram from video at 01:42 -->
```mermaid
flowchart RL
    subgraph OC["Output Chunks"]
        O1["This year our company engaged in many areas of research."]
        O2["#35;#35; Section 1: Medical Research"]
        O3["This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before."]
        O4["#35;#35; Section 2: Software Engineering"]
        O5["This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
    N1["Section that is about medical research, but language seems related to software engineering"] --> O3
    N2["Section that is about software engineering, but contains language related to medical research"] --> O5
```

So at kind of a high level, if you just glanced at this paragraph alone, it is almost like it's kind of about software engineering, just because it contains the word bug. And then likewise, down here, we have the software engineering section, and inside of it is the word infection vectors. Infection vectors is a little bit more of a medical term. So once again, we have a section that is about software engineering, but the language inside of it is kind of about medical research.

So now I want you to think about what would happen if we took these chunks and we add them into our RAG pipeline. Let's imagine that a user asked a question of something like, how many bugs did engineers fix this year?

<!-- diagram from video at 02:10 -->
```mermaid
flowchart LR
    T["Break the document up into many chunks. Put chunks relevant to the user’s question in the prompt."]
    Q["User’s Question<br/>How many bugs did engineers fix this year?"]
    subgraph C["Chunks of Text"]
        O1["This year our company engaged in many areas of research."]
        O2["#35;#35; Section 1: Medical Research"]
        O3["This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before."]
        O4["#35;#35; Section 2: Software Engineering"]
        O5["This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
    Q --> P["Answer the user's question about the financial document.<br/><br/>#lt;user_question#gt;<br/>{user_question}<br/>#lt;/user_question#gt;<br/><br/>#lt;report#gt;<br/><br/>#lt;/report#gt;"]
    C --> P
```

So now our job as a part of the RAG pipeline would be to find the chunks of text we have that are most relevant for the user's question. Well, the user said something about bugs.

So, well, at first glance, this chunk of text right here seems relevant just because it contains the word bug. So we might decide to take this chunk of text and add it as context into the overall prompt.

<!-- diagram from video at 02:40 -->
```mermaid
flowchart LR
    T["Break the document up into many chunks. Put chunks relevant to the user’s question in the prompt."]
    Q["User’s Question<br/>How many bugs did engineers fix this year?"]
    subgraph C["Chunks of Text"]
        O1["This year our company engaged in many areas of research."]
        O2["#35;#35; Section 1: Medical Research"]
        O4["#35;#35; Section 2: Software Engineering"]
        O5["This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
    Q --> P["Answer the user's question about the financial document.<br/><br/>#lt;user_question#gt;<br/>{user_question}<br/>#lt;/user_question#gt;<br/><br/>#lt;report#gt;<br/>This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before.<br/>#lt;/report#gt;"]
    C --> P
```

And as you can tell right away, this is a huge error. The user wants to understand something about software engineering from the report.

So we definitely wanted this section, but we erroneously got something about medical research instead. So this is an example where a chunking strategy can easily introduce huge errors and very bad context inserts into your prompt. So to solve this problem, we're going to spend a lot of time thinking about how we're going to take our original source document and break it up into different chunks of text.

<!-- diagram from video at 03:09 -->
*(on screen at 03:09: slide "Chunking Strategies", subtitle "How do we divide text?", three cards side by side)*

**Size Based**

Divide the text into strings of equal length

- Include overlap on each side of the chunk to include some context
- Easy to implement, but might break up related content into separate chunks

**Structure Based**

Divide the text based upon the structure (headers, paragraphs, sections)

- Avoids breaking up related content into multiple chunks
- Requires us to understand the structure of the document beforehand

**Semantic Based**

Divide text into groups of related sentences or sections

- Requires us to understand the meaning of individual sentences
- Computationally expensive, but more relevant chunks

In this video, we're going to cover three different chunking strategies or methods to divide our document into separate chunks of text, each of which have some feature or some technique meant to address the problem that we just saw.

So we are going to discuss size-based chunking, structure-based, and semantic-based. The first one we're going to cover is size-based chunking. This is where we take our big old document, so a big chunk of text, and we just divide it into a number of strings of equal length. This is by far the easiest technique to implement, and it's also probably the one you're going to see most often in production implementations.

So let's take a look at how size-based chunking is done.

<!-- diagram from video at 03:50 -->
```mermaid
flowchart LR
    T["Source document has 325 characters.<br/>We could get 3 chunks, each about ~108 characters"]
    subgraph SD["Source Document"]
        A1["This year our company engaged in many areas of research.<br/><br/>#35;#35; Section 1: Medical Research<br/><br/>This year saw signific"]
        A2["ant strides in our understanding of XDR-47, a “bug” we have not seen before.<br/><br/>#35;#35; Section 2: Software Engineeri"]
        A3["ng<br/><br/>This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
    subgraph OC["Output Chunks"]
        O1["This year our company engaged in many areas of research.<br/><br/>#35;#35; Section 1: Medical Research<br/><br/>This year saw signific"]
        O2["ant strides in our understanding of XDR-47, a “bug” we have not seen before.<br/><br/>#35;#35; Section 2: Software Engineeri"]
        O3["ng<br/><br/>This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
    A1 --> O1
    A2 --> O2
    A3 --> O3
```

With size-based chunking, we're going to take our original document and divide it into some number of strings of more or less equal length. In our particular case, we have a source document with about 325 characters. So we could decide just completely arbitrarily to divide that into three separate chunks, and that means each chunk would have about 108 characters or so.

So we might take the first 108 characters, put them into chunk 1, the next 108, put them into chunk 2, and just repeat for the entire document. Now, very simple technique, but right away it has a big downside, and that is that each chunk is probably going to end up with some number of cutoff words inside of it.

<!-- diagram from video at 04:20 -->
*(on screen at 04:20: slide "Sized Based Downsides", two bullets; on the right the three output chunks of the diagram above)*

- Each chunk has some cutoff text
- Each chunk lacks context

You can see right away the first chunk has the word significant cutoff, so it's just significant in the first chunk, and then it ends the word in the next one. In addition, each chunk ends up lacking context.

So, for example, the third chunk down here, unfortunately, does not really include the section header that was right above it. And this section header would have provided a lot of context on what this text right here is really talking about. So to solve this problem that starts to come up right away if you use size-based chunking, we can implement a overlap strategy.

<!-- diagram from video at 04:57 -->
```mermaid
flowchart LR
    T["Workaround: Each chunk gets some overlap with neighboring chunks"]
    subgraph SD["Source Document"]
        A1["This year our company engaged in many areas of research.<br/><br/>#35;#35; Section 1: Medical Research<br/><br/>This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before.<br/><br/>#35;#35; Section 2: Software Engineering<br/><br/>This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
    subgraph OC["Output Chunks"]
        O1["This year our company engaged in many areas of research.<br/><br/>#35;#35; Section 1: Medical Research<br/><br/>This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before."]
    end
    A1 --> O1
```

*(on screen: in the source document a solid outline marks the original chunk 1 and a dashed outline extends it by the overlap; the arrow leaves that outlined area)*

An overlap strategy is where we are still going to do size-based chunking, but we're also going to include a little bit of overlap from the neighboring chunks.

So, for example, we have the original chunk 1 right here, but we might decide to include just a number of characters from the next chunk down. So in this case, we might include the rest of the word significant plus the end of that entire sentence. So we would end up with a chunk that looks like this that just has a little bit more meaning to it. And then for chunk 2, we would still have the body be this area right here, but we'd include an overlap of some number of characters from before the chunk and after the chunk.

<!-- diagram from video at 05:25 -->
```mermaid
flowchart LR
    T["Workaround: Each chunk gets some overlap with neighboring chunks"]
    subgraph SD["Source Document"]
        A2["This year our company engaged in many areas of research.<br/><br/>#35;#35; Section 1: Medical Research<br/><br/>This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before.<br/><br/>#35;#35; Section 2: Software Engineering<br/><br/>This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
    subgraph OC["Output Chunk"]
        O2["#35;#35; Section 1: Medical Research<br/><br/>This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before.<br/><br/>#35;#35; Section 2: Software Engineering<br/><br/>This division dedicated significant"]
    end
    A2 --> O2
```

*(on screen: in the source document a solid outline marks the original chunk 2 and a dashed outline extends it by the overlap before and after it; the arrow leaves that outlined area)*

So with this strategy, we are going to end up with a decent amount of duplicated text. For example, in this case, we have section 1 medical research inside the second chunk, and that was also included inside the first one as well.

<!-- visual at 05:41 skipped: the instructor flips back to the chunk 1 overlap slide and forward again, same illustration as the two diagrams above -->

So there is duplication of text, but the upside here is that each chunk of text has, in general, a little bit more context provided for it. The next kind of strategy that you're going to see is structure-based chunking.

<!-- visual at 05:52 skipped: the "Chunking Strategies" slide again, same illustration as above -->

This is where we are going to divide up the text based upon the overall structure of our document. So we might try to find headers or paragraphs or general sections and use those as our dividing lines for each chunk. Implementing this strategy of chunking with our document would be really easy because our document is written with markdown syntax.

<!-- diagram from video at 06:08 -->
```mermaid
flowchart LR
    subgraph SD["Source Document"]
        A1["This year our company engaged in many areas of research."]
        A2["#35;#35; Section 1: Medical Research<br/><br/>This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before."]
        A3["#35;#35; Section 2: Software Engineering<br/><br/>This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
    subgraph OC["Output Chunks"]
        O1["This year our company engaged in many areas of research."]
        O2["#35;#35; Section 1: Medical Research<br/><br/>This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before."]
        O3["#35;#35; Section 2: Software Engineering<br/><br/>This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
    A1 --> O1
    A2 --> O2
    A3 --> O3
```

We know that because it has the little pounds right here, the double hashes for each section.

So we might look for these little pound symbols, and then say that every time we see this kind of symbol, that means we must be starting a brand new section. So we could very easily write out some code to programmatically split on the double hash characters, and we would end up with some pretty well-formed sections, like what you see right here. Now this might sound like a fantastic strategy, but unfortunately, reality just doesn't favor it quite so often. In many cases, you are going to be trying to ingest documents that are not formatted with markdown syntax at all.

They might be plain PDF documents that just contain plain text, in which case you will not get these very clearly delineated sections. So again, even though this seems like a great technique, implementing it can be really challenging, especially if you do not have any guarantees around the structure of your different documents. The last chunking strategy that we are going to discuss is semantic-based chunking.

<!-- visual at 07:02 skipped: the "Chunking Strategies" slide again, same illustration as above -->

This is where you might take all of your text, divide it up into sentences or sections, and then use some kind of natural language processing technique to figure out how related each consecutive sentence is.

You'll then build up your chunks out of groups of these somehow related sentences or sections. Now, as you can tell just by the description, this is by far definitely a more advanced technique, so we're not going to look too closely into the actual implementation. The only reason I mention it at all is just to make it clear that there's really no set, finite, fixed number of chunking strategies. There's really an infinite number of ways in which we can decide to divide up our text.

And so deciding upon which method you use really comes down to your particular use case and what guarantees you have around the documents that you are trying to ingest. Now, before we move on, I want to go over a very quick example with you. So I've got a Jupyter notebook put together with three different chunking strategies implemented inside of it. So I would encourage you to find a notebook called 001 chunking.

<!-- diagram from video at 08:02 -->
*(on screen at 08:02: VS Code, notebook `001_chunking.ipynb`, first cell: the function `chunk_by_char`, same code as the page block "def chunk_by_char" below, with this comment line above it)*

```python
# Chunk by a set number of charactesr
```

Also make sure that you download the accompanying report.md file and place it inside the same directory as that notebook. This report.md file has a little sample kind of fictional report inside of it that we're going to use for testing purposes as we learn about how to implement a RAG pipeline.

<!-- diagram from video at 08:14 -->
*(on screen at 08:14: editor tab `report.md`, a long Markdown report titled "Annual Interdisciplinary Research Review: Cross-Domain Insights"; after "## Executive Summary" and its paragraph come these lines, then one long paragraph per "## " section)*

```markdown
## Table of Contents

1.  Executive Summary
2.  Table of Contents
3.  Methodology
4.  Section 1: Medical Research - Understanding XDR-471 Syndrome
5.  Section 2: Software Engineering - Project Phoenix Stability Enhancements
6.  Section 3: Financial Analysis - Q3 Performance and Outlook
7.  Section 4: Scientific Experimentation - Characterization of Material Composite XT-5
8.  Section 5: Legal Developments - Navigating IP Precedents and Regulatory Shifts
9.  Section 6: Product Engineering - Finalizing Model Zircon-5 Specifications
10. Section 7: Historical Research - Re-evaluating the Galveston Accords (1921)
11. Section 8: Project Management - Progress on Project Cerberus Phase 2B
12. Section 9: Pharmaceutical Development - Compound CTX-204b Phase IIa Update
```

So inside of here, you'll find a couple of different cells. The first one contains a sample implementation of a chunk by character.

So this is an implementation based upon the size-based strategy, where we are going to divide up our text into strings of equal length that also have some amount of overlap on them. You'll notice that the arguments are going to be the text, the size of each chunk, and then some amount of chunk overlap. So again, that is the number of characters we want to have on either side of the chunk. The next cell shows how we might chunk by sentence.

<!-- diagram from video at 08:58 -->
*(on screen at 08:58: second cell: the function `chunk_by_sentence`, same code as the page block "def chunk_by_sentence" below, with these two lines above it)*

```python
# Chunk by sentence
import re
```

So very similar idea, but now I'm using a regular expression to split the text up into individual sentences. And then each chunk will be formed out of some number of sentences with optionally a little bit of overlap on each side. And then finally, if we have really strong guarantees around the structure of our document and its exact contents, we might try to use a chunk by section, which would be a example of structure-based chunking.

<!-- diagram from video at 09:05 -->
*(on screen at 09:05: third cell: the function `chunk_by_section`, same code as the page block "def chunk_by_section" below, without `import re` and with this comment line above it)*

```python
# Chunk by section
```

So in this example, it's going to look for a new line character and then two pound signs and then a space, and that is going to be our separation criteria.

So we would get kind of executive summary would be the first chunk.

<!-- visual at 09:22 skipped: live editor, `report.md` again, the instructor points at the "## " headings where the splits would fall; no new text -->

Well, technically the second one, this would be the first chunk up here, but then we would get everything inside the executive summary all the way down to the table of contents. That would start off our second chunk. And then the next chunk would be the methodology and then section one and so on.

This will give us the best formatting for each chunk because each chunk will consist of exactly one section, but it really only works because we have a guarantee around the structure of the document. We know it is marked down and we know that we're only going to see that new line pound pound space in the case that we have a new section beginning. Now let's test each of these really quickly. So back inside my notebook, I'm going to go down to the bottom cell and I'm going to first try out the chunk by character.

So I'm opening up the file, getting all the text out of it. I'm going to chunk by character and then just print out each chunk with a little separator between each one.

<!-- diagram from video at 10:07 -->
*(on screen at 10:07: last cell of the notebook, after the instructor changed the call to `chunk_by_char`)*

```python
with open("./report.md", "r") as f:
    text = f.read()

chunks = chunk_by_char(text)

[print(chunk + "\n----\n") for chunk in chunks]
```

So I'll run that and now we'll see that we get our first chunk right here, second, and so on.

<!-- diagram from video at 10:22 -->
*(on screen at 10:22: cell output with the defaults, first four chunks; long lines are wrapped by the output area)*

```text
# **Annual Interdisciplinary Research Review: Cross-Domain Insights**

## Executive Summary

This report synthesizes the key findings and ongoing rese
----

ngs and ongoing research efforts across the organization's diverse operational and R&D departments for the past fiscal year. Our strength lies in the
----

trength lies in the cross-pollination of ideas and methodologies, driving innovation and addressing complex challenges that transcend traditional disc
----

end traditional disciplinary boundaries. This year's review highlights significant progress in ten critical areas. Advances in **Medical Research** fo
----
```

And right away, you can see that the default settings do not produce very good chunks.

So the default settings are a chunk length of 150 with a overlap of 20. So in this case, each chunk doesn't really provide a whole lot of meaning. Like what does this sentence right here really do for us? And can we really use it to answer any user question?

I don't know. Maybe not. So we might decide to dramatically change our default settings here. Maybe I want a chunk length of 500 with a overlap of 150.

Let's see if that gives us something a little bit better.

<!-- diagram from video at 10:52 -->
*(on screen at 10:52: the call changed to a chunk length of 500 and an overlap of 150, then the first two chunks of the new output)*

```python
chunks = chunk_by_char(text, 500, 150)
```

```text
# **Annual Interdisciplinary Research Review: Cross-Domain Insights**

## Executive Summary

This report synthesizes the key findings and ongoing research efforts across the organization's diverse operational and R&D departments for the past fiscal year. Our strength lies in the cross-pollination of ideas and methodologies, driving innovation and addressing complex challenges that transcend traditional disciplinary boundaries. This year's review highlights significant progress in ten critical ar
----

ddressing complex challenges that transcend traditional disciplinary boundaries. This year's review highlights significant progress in ten critical areas. Advances in **Medical Research** focused on the rare XDR-471 syndrome, yielding new diagnostic insights. Concurrently, **Software Engineering** tackled persistent stability issues, implementing key fixes identified through error code analysis (e.g., `ERR_MEM_ALLOC_FAIL_0x8007000E`). **Financial Analysis** revealed mixed quarterly performance,
----
```

Okay. That's a little bit better than what we had before. So now I can start to see the formation of actual individual sections here that give us a little bit of information.

You'll also very quickly start to notice the overlaps. So I can see addressing complex challenges. Well, it turns out that exact phrase is included inside of the chunk right above. So that's an example of the overlapping that we get.

All right. Next up, let's try our second strategy, which is chunk by sentence. And again, I'm going to use the default arguments.

<!-- diagram from video at 11:30 -->
*(on screen at 11:30: the call changed to `chunk_by_sentence`, then the first chunk of the output and the start of the second, which continues below the visible area)*

```python
chunks = chunk_by_sentence(text)
```

```text
# **Annual Interdisciplinary Research Review: Cross-Domain Insights**

## Executive Summary

This report synthesizes the key findings and ongoing research efforts across the organization's diverse operational and R&D departments for the past fiscal year. Our strength lies in the cross-pollination of ideas and methodologies, driving innovation and addressing complex challenges that transcend traditional disciplinary boundaries. This year's review highlights significant progress in ten critical areas. Advances in **Medical Research** focused on the rare XDR-471 syndrome, yielding new diagnostic insights. Concurrently, **Software Engineering** tackled persistent stability issues, implementing key fixes identified through error code analysis (e.g., `ERR_MEM_ALLOC_FAIL_0x8007000E`).
----

Concurrently, **Software Engineering** tackled persistent stability issues, implementing key fixes identified through error code analysis (e.g., `ERR_MEM_ALLOC_FAIL_0x8007000E`). **Financial Analysis** revealed mixed quarterly performance, prompting strategic reviews, particularly concerning resource allocation impacting R&D pipelines. Crucial developments were also seen in **Scientific Experimentation**, where novel material properties were characterized, potentially impacting future product lines. Our **Legal Developments** team navigated complex precedents, particularly in intellectual property related to the _Synergy Dynamics_ case, ensuring compliance and
```

And this one actually looks like it's pretty strong.

So this should give us five sentences by default in each chunk with one sentence of overlap. And we are using a regular expression to split up each sentence. So there might be cases where it doesn't split a sentence correctly, but at first glance, yeah, I'd say this looks pretty good. Each chunk appears to give us a solid amount of information.

And then finally, we can try out chunk by section. Now run that.

<!-- diagram from video at 11:55 -->
*(on screen at 11:55: the call changed to `chunk_by_section`, then the first chunk, only the title line, and the start of the second, which continues below the visible area)*

```python
chunks = chunk_by_section(text)
```

```text
# **Annual Interdisciplinary Research Review: Cross-Domain Insights**

----

Executive Summary

This report synthesizes the key findings and ongoing research efforts across the organization's diverse operational and R&D departments for the past fiscal year. Our strength lies in the cross-pollination of ideas and methodologies, driving innovation and addressing complex challenges that transcend traditional disciplinary boundaries. This year's review highlights significant progress in ten critical areas. Advances in **Medical Research** focused on the rare XDR-471 syndrome, yielding new diagnostic insights. Concurrently, **Software Engineering** tackled persistent stability issues, implementing key fixes identified through error code analysis (e.g., `ERR_MEM_ALLOC_FAIL_0x8007000E`). **Financial Analysis** revealed mixed quarterly performance, prompting strategic reviews, particularly concerning resource allocation impacting R&D pipelines.

Crucial developments were also seen in **Scientific Experimentation**, where novel material properties were characterized, potentially impacting future product lines. Our **Legal Developments** team navigated complex precedents, particularly in intellectual property related to the _Synergy Dynamics_ case, ensuring compliance and
```

And now we can see that the first chunk is not going to contain a lot of useful information, but everything after that is really, really strong because we are getting exactly a single section each time. I get just the executive summary and then the table of contents and then section one, section two, section three, and so on.

<!-- diagram from video at 12:07 -->
*(on screen at 12:07: the output scrolled down to the third chunk; after item 11 the output shows a line "...")*

```text
----

Table of Contents

1.  Executive Summary
2.  Table of Contents
3.  Methodology
4.  Section 1: Medical Research - Understanding XDR-471 Syndrome
5.  Section 2: Software Engineering - Project Phoenix Stability Enhancements
6.  Section 3: Financial Analysis - Q3 Performance and Outlook
7.  Section 4: Scientific Experimentation - Characterization of Material Composite XT-5
8.  Section 5: Legal Developments - Navigating IP Precedents and Regulatory Shifts
9.  Section 6: Product Engineering - Finalizing Model Zircon-5 Specifications
10. Section 7: Historical Research - Re-evaluating the Galveston Accords (1921)
11. Section 8: Project Management - Progress on Project Cerberus Phase 2B
...
```

So once again, which strategy you use entirely comes down to the nature of your document and what guarantees you have around its structure. For us, chunk by section looks fantastic, but if we are expecting to receive a user provided documents where there are no guarantees around the formatting of each document, then using chunk by section is probably not going to work out in the long run.

<!-- visual at 12:22 skipped: live editor, the instructor scrolls back up over the three function cells while summing up; no new code -->

In that case, we might fall back to chunk by sentence, but even this might not work pretty well, work out pretty well. Imagine that we are trying to chunk user provided code, for example.

Well, if we try to split code up into individual sentences, we are probably going to get a lot of unexpected results because code tends to have periods in very unexpected places. So that might mean that we just fall back to the old reliable standard, which is chunk by character. Chunk by character is not guaranteed to give you the best results, but it's going to work vast majority of the time and it's going to work out reasonably well.

### Lesson notes

Download `report.zip` from the Downloads section at the end of this lesson, unzip it, and put `report.md` in the same folder as your code. The notebooks for this course aren't available here.

Text chunking is one of the most critical steps in building a RAG (Retrieval Augmented Generation) pipeline. How you break up your documents directly impacts the quality of your entire system. A poor chunking strategy can lead to irrelevant context being inserted into your prompts, causing your AI to give completely wrong answers.

![One source document, an annual financial report, with an arrow to six boxes labeled "Chunk #1" through "Chunk #6".](images/03ad074a9e3f.png)

Consider this example: you have a document with sections on medical research and software engineering. If you chunk poorly, a user asking "How many bugs did engineers fix this year?" might get information about medical research instead of software engineering, simply because the medical section happened to contain the word "bug" in a different context.

![Output chunks where the medical research section says a "bug" and the software engineering section says "infection vectors".](images/0a0f4bb26fa8.png)

This demonstrates why chunking strategy matters so much. The goal is to create chunks that maintain semantic coherence and provide meaningful context when retrieved.

![The user's question and a chunk of the document calling XDR-47 a "bug" go into the prompt's user_question and report tags.](images/a62744c2b485.png)

### Three Main Chunking Strategies

![Size-based adds overlap for context, structure-based needs a known structure, semantic-based is costly but more relevant.](images/6bbe9453171b.png)

There are three primary approaches to chunking text, each with distinct advantages and trade-offs:

- **Size-based:** Divide text into strings of equal length
- **Structure-based:** Split based on document structure (headers, paragraphs, sections)
- **Semantic-based:** Group related sentences or sections using NLP techniques

### Size-Based Chunking

Size-based chunking is the most straightforward approach. You simply divide your document into chunks of approximately equal character or word count. It's easy to implement and works reliably across different document types.

![A 325-character document split into 3 chunks of about 108 characters, cutting words in two, such as "signific" then "ant".](images/351205586172.png)

However, this approach has clear downsides. Words get cut off mid-sentence, and chunks lose important context. For example, a chunk might not include the section header that would explain what the content is actually about.

![Three size-based chunks cut mid-word: "signific" ends the first, "ant strides" starts the second, and "ng" starts the third.](images/fecf35c6b775.png)

The solution is to add overlap between chunks. Each chunk includes some characters from neighboring chunks, ensuring better context preservation and avoiding abrupt cutoffs.

![Overlap widens a chunk in the source document so the output chunk keeps the whole Section 1 and Section 2 headers.](images/46f5d3dc0aaa.png)

Here's a basic implementation of character-based chunking with overlap:

```python
def chunk_by_char(text, chunk_size=150, chunk_overlap=20):
    chunks = []
    start_idx = 0
    
    while start_idx < len(text):
        end_idx = min(start_idx + chunk_size, len(text))
        chunk_text = text[start_idx:end_idx]
        chunks.append(chunk_text)
        
        start_idx = (
            end_idx - chunk_overlap if end_idx < len(text) else len(text)
        )
    
    return chunks
```

### Structure-Based Chunking

Structure-based chunking leverages the natural organization of your documents. If you're working with markdown files, you can split on headers. For other formats, you might split on paragraphs or other structural elements.

![Source document split at its markdown headers into three chunks: an opening line, Medical Research, and Software Engineering.](images/a07a9c97f7bd.png)

This approach works beautifully when you have guarantees about document structure. For markdown documents, you can split on section headers:

```python
import re

def chunk_by_section(document_text):
    pattern = r'\n## '
    return re.split(pattern, document_text)
```

The major limitation is that many documents don't have consistent structure. Plain text files, PDFs, or user-uploaded documents might not have clear structural markers to split on.

### Semantic-Based Chunking

Semantic-based chunking is the most sophisticated approach. It analyzes the meaning and relationships between sentences to group related content together. This typically involves:

- Breaking text into sentences
- Using NLP techniques to measure semantic similarity
- Grouping related sentences into coherent chunks

While this can produce the highest quality chunks, it's computationally expensive and more complex to implement. For most applications, the simpler approaches work well enough.

### Practical Implementation

Here's a sentence-based chunking function that offers a good middle ground:

```python
def chunk_by_sentence(text, max_sentences_per_chunk=5, overlap_sentences=1):
    sentences = re.split(r'(?<=[.!?])\s+', text)
    chunks = []
    start_idx = 0
    
    while start_idx < len(sentences):
        end_idx = min(start_idx + max_sentences_per_chunk, len(sentences))
        current_chunk = sentences[start_idx:end_idx]
        chunks.append(' '.join(current_chunk))
        
        start_idx += max_sentences_per_chunk - overlap_sentences
        
        if start_idx < 0:
            start_idx = 0
    
    return chunks
```

### Choosing the Right Strategy

Your choice of chunking strategy depends entirely on your specific use case:

- **Consistent document structure:** Use structure-based chunking for the cleanest results
- **Mixed document types:** Sentence-based chunking often works well
- **Code or technical content:** Character-based chunking is most reliable
- **Unknown document formats:** Character-based chunking is your safest bet

Remember that chunking is often an iterative process. Start with a simple approach, test it with your specific documents and use cases, then refine based on the results. The "best" chunking strategy is the one that works reliably for your particular data and requirements.

### Downloads

- Sample report (report.zip)Contains report.md, the fictional report this section searches.[Download](https://academy.claude.com/assets/v1/report-k0tv13nc.zip)
