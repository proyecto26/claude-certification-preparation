# Reranking results

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/reranking-results · 7 min

### Video: Reranking results

The hybrid-based retrieval approach that we have implemented is working pretty well. So as we saw at the end of the last video, if we search for what happened with this incident, we're going to get first the cybersecurity and then software engineering. However, there are still some weak points inside our retrieval process. Let me show you an example.

I'm going to update the query here to be, what did the engineering team, and notice I put in not engineering, but just an abbreviation of ENG. What did the engineering team do with incident 2023? So now that I am asking specifically about the engineering team and the incident, I would kind of expect to see section 2 pop up a little bit. Because remember, section 2 is about software engineering and the software engineering team, and inside of the body of the section, there is mention of this incident.

So now, this query, in my mind, personally, I think this really is the most relevant section. But if I rerun this, we're going to see that we still end up getting section 10 and then section 2. So it's clear that even though we have added in a lot of complexity, well, again, still a couple of rough edges. So in this video, we're going to take a look at yet another technique that we can add in to improve our retrieval accuracy.

This technique is referred to as re-ranking. And the idea behind this is super simple. After going through everything that we just covered in the last video, so we're going to still run our vector index and the BM25 index and merge the results, we're then going to add in another post-processing step, something called a re-ranker.

The re-ranker is going to take some number of our search results and pass them off to Claude inside of a prompt. So here's a sample prompt that we might use for a re-ranker. We are going to ask Claude to take a look at the user's question, specifically what happened with incident so-and-so. And then we're going to provide all the different documents that we have currently found that seem to be somehow related to the user's question.

And then we're going to give Claude a very simple task. We're going to ask Claude to return the three most relevant. And it doesn't have to be three. It's just going to be some number of the most relevant documents in order of decreasing relevance.

So in other words, go through all the supposedly relevant documents and just re-order them or re-rank them so that the most relevant document is at the top. So Claude is going to take in the instructions. And of course, it's going to execute the task perfectly and send us back a re-order list of relevant documents. To understand how this really works, let's take a look at a notebook where I have implemented this re-ranking strategy.

So back over here, I've opened up a new notebook called 006 underscore re-ranking. There is a ton of setup code inside of here. And then eventually we get to the implementation of a function called re-ranker FN. This function is going to be called automatically by the retriever.

After we have ran the initial search process with the vector index and the BM25 index. So we've already gotten back the initial results. We've already merged them. And now we're going to take these merge results and pass them into this re-ranker function.

So we are going to iterate over all those documents that we found. We're going to print them up in a nicely formatted XML structure. We're then going to insert that list into a larger prompt, the one you see right here. This prompt is asking Claude to take a look at the user's question and take a look at the documents that we have found already.

We are then going to ask Claude to return a list of documents in order of decreasing relevance. So the first documents that we get back should be the most relevant results. Then as usual, we're going to go ahead and use a assistant message pre-fill and a stop sequence just to ensure that we get back some well-formatted JSON. Remember, we could use tools here to ensure that we get back well-structured JSON.

But in this case, it would be a lot of extra work just to get some structured data back. And I think using this pre-fill with a stop sequence is definitely appropriate. Now, before I say anything else, there's something I want to clarify that might be a little confusing. You'll notice that in this prompt, I'm referring to some document IDs all over the place.

But in the diagram I showed you just a moment ago, there is no mention of any IDs whatsoever. So what are these document IDs exactly? Well, it really comes down to efficiency. If we use the prompt I showed you in that diagram just a moment ago and asked Claude to just give us back the most relevant documents or text chunks, we're essentially asking Claude to send us back the full text of every single text chunk.

This would be extremely inefficient because we would just be sitting around and waiting for Claude to copy the text out of each individual chunk. So a better solution would be to generate some random IDs ahead of time and assign them to each document or essentially text chunk. And then ask Claude to just return those IDs. This will be significantly more efficient because Claude can return just a very simple little bit of text that's going to tell us the exact order of chunks that we should be making use of.

Well, now that we understand how everything is working, let's actually run the notebook and see if we get some reasonable results. Now, I've already ran all the different cells inside of here. Make sure you run all the cells as well. I'll go down a little bit and get down to the very bottom here where I'm going to ask that same question as before.

What happened with incident 2023? So I'll run that and I'll get back same results we had previously, back when we had the just hybrid approach. So I got section 10 and then section 2. So nothing bad.

But now I'm going to update the query to the one that gave us just a little bit of trouble a moment ago with the hybrid approach. So what did the engineering team do with incident 2023? And again, my expectation here, my real hope is to see section 2 pop up to the top. And there's no guarantee that's going to happen.

You might get different results than I, but that's personally what I'm going to hope for. So I'm going to run this. And then sure enough, we do in fact get software engineering popped up to the top. So that's definitely a good result.

Claude has noticed that the user query here really cared about specifically the software engineering team and their relationship to this incident. Well, adding in this re-ranker was definitely a success. On the downside, it increases the latency of our search pipeline because now we have to wait for a call to Claude to resolve.

But on the plus side, it also, without a doubt, increases the accuracy of our search pipeline.

### Lesson notes

The notebooks for this course aren't available here.

The hybrid retrieval approach we've built works well, but there are still some rough edges. When you search for specific terms or use abbreviations, the results might not be perfectly ordered. For example, asking "What did the eng team do with INC-2023-Q4-011?" might return the cybersecurity section first, even though the software engineering section is more relevant to that specific query.

### LLM-Based Re-ranking

Re-ranking adds another post-processing step after merging results from your vector index and BM25 index. The concept is straightforward: take your search results and ask Claude to reorder them based on relevance to the user's question.

![Re-ranking flow: VectorIndex and BM25Index results merge, the reranker prompts Claude, and Claude returns a re-ordered list.](images/b552a90bd170.png)

Here's how the process works:

- Run your hybrid search (vector + BM25) as usual
- Merge the results like before
- Pass the merged results to a re-ranker function
- The re-ranker sends everything to Claude with a specific prompt
- Claude returns a reordered list of the most relevant documents

### System Prompts

The re-ranking prompt is designed to be clear and specific. You provide Claude with the user's question and all the documents that seem relevant, then ask for a simple task: return the most relevant documents in order of decreasing relevance.

A typical prompt structure looks like this:

```
You are tasked with finding the documents most relevant to a user's question.

<user_question>
What happened with INC-2023-Q4-011?
</user_question>

Here are documents that may be relevant:
<documents>
<document>Section 10...</document>
<document>Section 2...</document>
<document>Section 7...</document>
<document>Section 6...</document>
</documents>

Return the 3 most relevant docs, in order of decreasing relevance.
```



### Efficiency Considerations

Asking Claude to return full text chunks would be inefficient - you'd be waiting for Claude to copy large amounts of text. Instead, assign each text chunk a unique ID ahead of time. Then ask Claude to return just those IDs in the correct order.

This approach is much faster because Claude only needs to return a simple list like `["1p5g", "51n3", "ab83"]` instead of copying entire document sections.

### Implementation

The re-ranker function gets called automatically by your retriever after the initial hybrid search. Here's the basic structure:

```python
def reranker_fn(docs, query_text, k):
    # Format documents with IDs
    joined_docs = "\n".join([
        f"<document><document_id>{doc['id']}</document_id>"
        f"<document_content>{doc['content']}</document_content></document>"
        for doc in docs
    ])
    
    # Create prompt with user question and documents
    prompt = f"""You are about to be given a set of documents...
    {query_text}
    {joined_docs}
    """
    
    # Get Claude's response and parse the document IDs
    result = chat(messages, stop_sequences=["```"])
    return json.loads(result["text"])["document_ids"]
```

### Results

When you test the re-ranker with queries like "What did the eng team do with INC-2023-Q4-011?", you should see more relevant results at the top. Claude understands the context and can identify that a query about the engineering team should prioritize the software engineering section over other sections that merely mention the incident.

The trade-off is clear: re-ranking increases latency because you need to wait for Claude's response, but it significantly improves search accuracy by leveraging Claude's understanding of context and relevance.
