# Introducing Retrieval Augmented Generation

> Source: https://academy.claude.com/courses/building-with-the-claude-api/introducing-retrieval-augmented-generation · 5 min

### Video: Introducing Retrieval Augmented Generation

In this video in particular, I want to give you a really solid idea of what RAG is all about. To help you understand RAG, we're going to walk through a very quick example.

<!-- visual at 00:00 skipped: title card "Retrieval Augmented Generation (RAG)" on a dark background, on screen for the first 16 seconds -->

So I want you to imagine that you have a very large financial document, like the one seen on the right-hand side.

<!-- diagram from video at 00:17 -->
*(on screen at 00:17: slide "Claude with large documents", three bullets on the left; on the right a red panel captioned "Financial Doc, 800+ pages" with one page of a report, whose headings are listed below, the paragraphs under them are small filler print)*

- We might want to ask Claude questions about specific sections of a large document
  - “What risk factors does this company have?”
- It’s a private document - Claude won’t have any idea what is contained in it
- How can we get Claude to understand the contents?

```text
Corporation
Annual Financial Report - Fiscal Year 2024

1. Executive Summary
2. Management Discussion & Analysis
   Overview of Business Operations
   Market Conditions and Competitive Landscape
   Risk Factors
   • Fluctuations in raw material costs and supply chain disruptions
   • Changes in regulatory requirements across our operating regions
   • Technological disruptions and cybersecurity threats
   • Economic uncertainty in key markets
   • Foreign exchange rate volatility
   Future Outlook
```

There might be a tremendous amount of text in this. It might have anywhere from, who knows, 100 to 1,000 pages. And we might want to ask CLAUDE very specific questions about very specific areas of the document. For example, we might want to ask a question like, what risk factors does this company have? Now, presumably, this document might have some relevant information inside of it.

So we need to solve a very fundamental issue here. How do we get some information out of this document and into CLAUDE so it can help us answer our question? I want to show you two possible ways that we could solve this problem. So, option number one, we could take all of the text out of this document and just place it directly into a prompt, like the one you see on the right-hand side.

<!-- diagram from video at 00:57 -->
```mermaid
flowchart LR
    T["Option 1: Include the contents of the document in a prompt<br/>Extract all of the text from the document, and include it in a prompt with a question about the content"]
    D["Corporation<br/>Annual Financial Report - Fiscal Year 2024"]
    D --> P["Answer the user's question about the financial document.<br/><br/>#lt;user_question#gt;<br/>{user_question}<br/>#lt;/user_question#gt;<br/><br/>#lt;financial_document#gt;<br/>{financial_document}<br/>#lt;/financial_document#gt;"]
```

So we might ask CLAUDE to answer a user's question. We'll then put in the user question and then take all the text out of the document and put it into the prompt as well. Now, this is perhaps not the best solution. It might work.

<!-- diagram from video at 01:14 -->
*(on screen at 01:14: slide "Possibly not the best solution", four bullets on the left; on the right a small copy of the Option 1 diagram above)*

- There’s a hard limit on how much text we can feed into Claude - the document might be too long
- Claude gets slightly less effective with very long prompts
- Larger prompts **cost more** to process
- Larger prompts **take longer** to process

It also might not. Just so you know, there is a hard limit on how much text we can feed into CLAUDE. So if this document is really, really long and we take all the text out of it and feed all that text into CLAUDE, we might immediately end up getting an error.

Which means just right out the gate, this solution would not work if our document is really, really long. The second problem with this approach is that CLAUDE gets a little bit less effective as your prompt gets longer. So if you start putting a tremendous amount of text into a prompt, CLAUDE is going to have just a harder time understanding exactly what you want in answering your question because there is just a tremendous amount of information inside the prompt.

And then finally, larger prompts cost more money to process and take longer to process. So there is a financial burden here as well and a user experience burden because they just have to wait around longer to get back some kind of answer. So option number one might work in some scenarios. In other scenarios, it might fail entirely.

So with that in mind, let's take a look at option number two. Option number two is a little bit more complex. So option number two has two separate steps. In step one, we'll take all the text out of the document and break it up into small chunks.

<!-- diagram from video at 02:17 -->
```mermaid
flowchart LR
    T["Option 2: Break the document up into many chunks. Put chunks relevant to the user’s question in the prompt."]
    D["Corporation<br/>Annual Financial Report - Fiscal Year 2024"]
    subgraph C["Chunks of Text"]
        C1["Strategy Outlook"]
        C2["Balance Sheet"]
        C3["Risk Factors"]
        C4["Auditor’s Report"]
        C5["Key Performance Indicators"]
        C6["Market Data"]
    end
    D --> C
```

Then whenever a user asks a question, we're going to take their question and put it into the prompt as before. But we're also going to go through an extra little step. We're going to examine the user's question very closely. And we're going to find a chunk of text that seems most relevant to the user's question.

<!-- diagram from video at 02:34 -->
```mermaid
flowchart LR
    T["Option 2: Break the document up into many chunks. Put chunks relevant to the user’s question in the prompt."]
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

In this case, if a user asks us, what risk does this company face? And we have a chunk of text right here that seems to be about risk factors. We would then take that chunk of text and include it inside of the prompt.

<!-- diagram from video at 03:02 -->
```mermaid
flowchart LR
    T["Option 2: Break the document up into many chunks. Put chunks relevant to the user’s question in the prompt."]
    Q["User’s Question<br/>What risks does this company face?"]
    subgraph C["Chunks of Text"]
        C1["Strategy Outlook"]
        C2["Balance Sheet"]
        C4["Auditor’s Report"]
        C5["Key Performance Indicators"]
        C6["Market Data"]
    end
    Q --> P["Answer the user's question about the financial document.<br/><br/>#lt;user_question#gt;<br/>{user_question}<br/>#lt;/user_question#gt;<br/><br/>#lt;financial_document#gt;<br/>Risk Factors<br/>#lt;/financial_document#gt;"]
    C --> P
```

So now we are focusing all of Claude's attention on just this very small snippet of the overall financial document.

And hopefully Claude can do a much better job of answering the user's question than before when we were just putting all of the text of the document into the prompt. So option number two has a distinct set of upsides and downsides.

<!-- diagram from video at 03:15 -->
*(on screen at 03:15: slide with the headings "Upsides" and "Downsides", four bullets each; on the right a small copy of the 02:34 diagram)*

**Upsides**

- Claude can focus on only the most relevant content
- Scales up to very large documents
- Technique works with multiple documents
- Smaller prompt, which costs less and runs faster

**Downsides**

- Requires a pre-processing step
- Need some searching mechanism to find “relevant” chunks
- Included chunks might not contain all the context that Claude needs
- Many ways to chunk the text - which is best?

The upsides here are that Claude can focus on just the relevant content. Secondly, this can scale up to really, really large documents with a tremendous number of pages.

And it also works if we have multiple documents. We can take all these different documents, separate them all into chunks, and then once again, only include chunks relevant to a user's question inside of a prompt. This technique also generally leads to much smaller prompts, which means it's going to take less time to run, and it's going to cost us a lot less. But there are some big downsides to this approach as well.

First off, there's just naturally a lot more complexity. This requires a preprocessing step where we take all the text out of the document and split it into chunks. We also have to figure out some way of searching through all these chunks to find the ones that are most relevant to the user's question. And we even need to define what it means to be relevant to the user's question.

When we do find some relevant chunks and include them in the prompt, there's really no guarantee that they will contain all the context that Claude needs to actually answer the question. If the user asks, what risk does this company face? And we include only the risk factor section, that might include some other important area of the document, maybe strategy outlook, where some of those risks get addressed in some way. And then finally, there are many different ways in which we can split the text up.

So we could just take all the text out of the document and divide it into equal portions, or we could go through the document and find all these different headers and say for every header, we're going to make a new chunk. So we might have chunk one and then two and then three, somewhere down here.

<!-- visual at 04:45 skipped: the instructor steps back to the 02:17 and 03:02 slides, same illustration as above, pointing at the report headings; nothing new on screen -->

There are many different ways in which we can define what a chunk is. And so we have to do a little bit of evaluation and decide which technique is the best for our particular application.

So as you might guess, option number two is RAG.

<!-- diagram from video at 05:10 -->
*(on screen at 05:10: slide "This is Rag!", four bullets on the left; on the right the same small copy of the 02:34 diagram)*

- Many upsides, many downsides
- Many technical decisions to be made
- Requires preprocessing
- Requires a ‘search’ mechanism

It is retrieval augmented generation. As we just discussed, RAG has many big upsides and many big downsides as well. There's a lot of technical challenges around it.

It requires a pre-processing step. We also have to figure out some kind of searching mechanism to find those relevant chunks. We have to chunk documents. All in all, there's just a lot more work than option number one.

So whenever we are considering implementing RAG inside of an application, we really have to analyze all these different steps and figure out whether or not it is right for our particular use case. All right, so now that we have kind of a very, very high level understanding of what RAG is all about, let's start to take a look at the actual implementation of this process in just a moment.

### Lesson notes

Retrieval Augmented Generation (RAG) is a technique that helps you work with large documents that are too big to fit into a single prompt. Instead of cramming everything into one massive prompt, RAG breaks documents into chunks and only includes the most relevant pieces when answering questions.

### The Problem with Large Documents

Imagine you have an 800-page financial document and want to ask Claude specific questions about it, like "What risk factors does this company have?" You need to get the relevant information from the document to Claude somehow, but there are limits to how much text you can include in a prompt.

![The document is private, so Claude has no idea what it contains, with sections such as Executive Summary and Risk Factors.](images/9336e1577fd9.jpg)

### Option 1: Include Everything in the Prompt

The first approach is straightforward - extract all text from the document and stuff it into your prompt along with the user's question. Your prompt might look like this:

```
Answer the user's question about the financial document.

<user_question>
{user_question}
</user_question>

<financial_document>
{financial_document}
</financial_document>
```



![The whole financial report fed into the prompt above, headed "Possibly not the best solution", with limitations listed below.](images/0796a27b99d2.jpg)

This approach has serious limitations:

- There's a hard limit on prompt length - your document might be too long
- Claude becomes less effective with very long prompts
- Larger prompts cost more to process
- Larger prompts take longer to process

### Option 2: Break Documents into Chunks

RAG takes a smarter approach. First, you break the document into smaller chunks during a preprocessing step. Then, when a user asks a question, you find the chunks most relevant to their question and only include those in your prompt.

![Financial report split into six chunks of text, such as Strategy Outlook, Balance Sheet and Auditor's Report.](images/4d4ba3247078.jpg)

Here's how it works: if someone asks "What risks does this company face?" you'd search through your chunks, find the "Risk Factors" section, and include just that relevant chunk in your prompt.

![Six chunks such as Strategy Outlook, Balance Sheet and Market Data, with the user's question and a chunk fed into the prompt.](images/c853f036f94b.jpg)

### Benefits of RAG

- Claude can focus on only the most relevant content
- Scales up to very large documents
- Works with multiple documents
- Smaller prompts cost less and run faster

### Challenges with RAG

- Requires a preprocessing step to chunk documents
- Need a search mechanism to find "relevant" chunks
- Included chunks might not contain all the context Claude needs
- Many ways to chunk text - which approach is best?

For example, you could split documents into equal-sized portions, or you could create chunks based on document structure like headers and sections. Each approach has trade-offs you'll need to evaluate for your specific use case.

### When to Use RAG

RAG involves many technical decisions and requires more work than simply including everything in a prompt. You'll need to analyze whether the benefits outweigh the complexity for your particular application. It's especially valuable when working with very large documents, multiple documents, or when you need to optimize for cost and performance.

The key insight is that RAG trades simplicity for scalability and efficiency. While it requires more upfront work to implement properly, it enables you to work with document collections that would be impossible to handle with simple prompt stuffing.
