# Implementing the RAG flow

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/implementing-the-rag-flow · 15 min

### Video: Implementing the RAG flow

Now that we understand the entire RAG flow, we're going to walk through an example inside of another notebook called 003VectorDB. So in this notebook, I've provided a sample implementation of a vector database, and I've called it ClassVectorIndex right here. If you want to, feel free to take a glance at it, but I'll walk through everything you need to understand about it. Now in this notebook, we're going to walk through the entire RAG flow by implementing five different steps, the same five steps we just spoke about in the last video.

So let's get to it. Step number one, I have already opened up the file and read the text from it, specifically our report.md file, which should be in the same directory as this notebook. So in step one, we're going to chunk the text by section. I've already added in a function to help with that, so the same chunk by section function we had previously.

So to do our chunking process, I'll say chunks is chunk by section, and pass in all that text. And now, just to test things out and make sure I've got everything working correctly, I'll try printing out chunks at, how about, two? And I should see a printout of the table of contents, and then if I go to three, I should see the next section down, and then the next section, and so on. Next up, let's take care of step two.

So in step two, we're going to loop through all the different chunks that we just created and generate an embedding for each one. So for that, I'll say embeddings is generate embedding, and I'll pass in the chunk for chunk in chunks. We already saw the generate embedding function a moment ago. All that function is going to do is take in a little bit of text and generate an embedding for it.

So if I run this, it's going to take a little bit to actually execute, because we are making an API request for each chunk of text. And if I wanted to, I could, of course, also print out embeddings at zero, just to verify that, yes, we did, in fact, get the embeddings. Yep, there they are right there. Now, in step three, we're going to create our vector store and store all these different embeddings inside of it.

So I'm going to make an instance of the vector index, like so. After that, I'm going to loop through all the embeddings that we just created and add each of them one by one to this store. So we'll say for embedding and chunk, and I'm going to zip together embeddings and chunks. And then for each of those, I'm going to add a vector of the embedding and then a dictionary with content of chunk.

So let me explain why I'm doing this exactly. Why are we doing the zip operation? Why are we including this extra dictionary on here? As we just discussed, eventually, at some point in time, we're going to reach out to our vector database and get back a list of all the different related embeddings to the input.

Now, when we get back this list right here, just getting the number by itself, just getting the embedding is not really useful to us because the embedding, it doesn't really have a lot of meaning to you and I as developers. What we really care about is the text associated with that embedding. So usually, whenever you store these different embeddings inside of your vector database, you're also going to include either the text from the chunk that the embedding was generated from, or at least the ID of the chunk. Something to at least point you back to the original chunk text.

So in this case, I'm going to include the original chunk text along with each embedding. Again, just so when we do the lookup later on, and I get back the most similar chunks, I've got the actual text that I'm looking for. All right, I'm going to run that and it should take just a moment and now step four. So this would be some time later, eventually a user is going to ask a question.

So now we want to generate an embedding for it. So we'll say user embedding will be generate embedding. And my question here, I'm going to pass in as a plain string. I'll say something like, what did the software engineering depth do last year?

So I'll run that, get the embedding. And now finally, here's where we go and find our relevant documents. So I want to search the store with the embedding and I want to find the two most relevant chunks, not just the most relevant. I want to get the two chunks that seem to be most relevant to this question right here.

So for that, I'll do a results store.search. I'm going to pass in the user embedding. And I'm going to pass in another argument here of two, because I want to find the two most relevant chunks. And then I will print out for doc and distance in results.

I'm going to print out the distance, a new line, and then the documents content. And because each chunk here is really, really large, I'm going to print out just the first 200 characters and then another new line like so. And I'll run this and there's our results. So we get back section two as our best results.

We also see the cosine distance here. So it's 0.71. And the next closest chunk is at 0.72. And that was the methodology section.

So these were the two chunks that were found most relevant for the user query that we just submitted. All right. So that is our entire RAG workflow. Now, all this works, but there is one or two scenarios where everything doesn't quite work as expected.

So there are still a couple of improvements that we could add into our workflow. And let's start to discuss those in just a moment. .

### Lesson notes

Download `report.zip` from the Downloads section at the end of this lesson, unzip it, and put `report.md` in the same folder as your code. The notebooks for this course aren't available here.

This walkthrough demonstrates the complete RAG (Retrieval-Augmented Generation) implementation using a practical example. We'll build a vector database from scratch and execute all five steps of the RAG workflow using a sample report document.

### Setting Up the Vector Database

The implementation uses a custom `VectorIndex` class that handles storing embeddings and performing similarity searches. This class provides the core functionality we need for our vector database operations.

### The Five-Step RAG Implementation

#### Step 1: Chunk the Text by Section

First, we load and chunk our source document using the same section-based chunking approach from earlier:

```python
with open("./report.md", "r") as f:
    text = f.read()

chunks = chunk_by_section(text)
```

This breaks our report into logical sections that can be processed independently.

#### Step 2: Generate Embeddings for Each Chunk

Next, we create embeddings for every chunk using a list comprehension:

```python
embeddings = [generate_embedding(chunk) for chunk in chunks]
```

This step involves multiple API calls, so it takes some time to complete. Each chunk gets converted into a numerical vector representation.

#### Step 3: Store Embeddings in the Vector Database

Now we create our vector store and populate it with both embeddings and their associated text:

```python
store = VectorIndex()

for embedding, chunk in zip(embeddings, chunks):
    store.add_vector(embedding, {"content": chunk})
```

The key insight here is that we store both the embedding and the original text. Just getting back a list of numbers isn't useful - we need the actual text content that corresponds to those embeddings. This metadata allows us to retrieve meaningful results later.

#### Step 4: Generate User Query Embedding

When a user asks a question, we convert it to the same embedding format:

```python
user_embedding = generate_embedding("What did the software engineering dept do last year?")
```

This creates a vector representation of the user's question that can be compared against our stored embeddings.

#### Step 5: Search and Retrieve Relevant Chunks

Finally, we search our vector store to find the most similar content:

```python
results = store.search(user_embedding, 2)

for doc, distance in results:
    print(distance, "\n", doc["content"][0:200], "\n")
```

This returns the two most relevant chunks along with their cosine distance scores. Lower distances indicate higher similarity.

![User query vector "0.1, 0.89" goes to the vector database, which returns "0.295, 0.955" for the software engineering section.](images/ab085290667b.png)

### Understanding the Results

The search returns results ranked by relevance. In our example, the software engineering section had the lowest distance (0.71), making it the most relevant match. The methodology section came second with a distance of 0.72.

The distance metric helps you understand how confident the system is about the relevance of each result. Closer distances mean better matches to the user's query.

### Why Store Text with Embeddings

A crucial design decision is storing the original text alongside each embedding. Without this, you'd only get back arrays of numbers, which aren't useful for generating responses. By including the source text, you can immediately use the retrieved chunks to provide context for your language model.

This completes the core RAG workflow, though there are additional optimizations and improvements that can enhance performance in real-world scenarios.

### Downloads

- Sample report (report.zip)Contains report.md, the fictional report this section searches.[Download](https://academy.claude.com/assets/v1/report-k0tv13nc.zip)
