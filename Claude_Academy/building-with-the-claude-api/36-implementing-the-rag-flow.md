# Implementing the RAG flow

> Source: https://academy.claude.com/courses/building-with-the-claude-api/implementing-the-rag-flow · 15 min

### Video: Implementing the RAG flow

Now that we understand the entire RAG flow, we're going to walk through an example inside of another notebook called 003VectorDB.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: VS Code notebook `003_vectordb.ipynb` before any step is written; four collapsed cells, one cell that was already run, and five cells that hold only a comment each)*

```python
# Client Setup
# Chunk by section
# Embedding Generation
# VectorIndex implementation

with open("./report.md", "r") as f:
    text = f.read()

# 1. Chunk the text by section

# 2. Generate embeddings for each chunk

# 3. Create a vector store and add each embedding to it

# 4. Some time later, a user will ask a question. Generate an embedding for it

# 5. Search the store with the embedding, find the 2 most relevant chunks
```

So in this notebook, I've provided a sample implementation of a vector database, and I've called it classVectorIndex right here.

<!-- diagram from video at 00:13 -->
*(on screen at 00:13: the "# VectorIndex implementation" cell expanded for a few seconds; only these first lines are visible, the rest of the class is never scrolled into view)*

```python
# VectorIndex implementation
import math
from typing import Callable, Optional, Any, List, Dict, Tuple


class VectorIndex:
    def __init__(
        self,
        distance_metric: str = "cosine",
        embedding_fn: Optional[Callable[[str], List[float]]] = None,
    ):
        self.vectors: List[List[float]] = []
        self.documents: List[Dict[str, Any]] = []
        self._vector_dim: Optional[int] = None
        if distance_metric not in ["cosine", "euclidean"]:
            raise ValueError("distance_metric must be 'cosine' or 'euclidean'")
        self._distance_metric = distance_metric
```

If you want to, feel free to take a glance at it, but I'll walk through everything you need to understand about it. Now in this notebook, we're going to walk through the entire RAG flow by implementing five different steps, the same five steps we just spoke about in the last video.

So let's get to it. Step number one, I have already opened up the file and read the text from it, specifically our report.md file, which should be in the same directory as this notebook. So in step one, we're going to chunk the text by section.

I've already added in a function to help with that, so the same chunk by section function we had previously. So to do our chunking process, I'll say chunks is chunk by section, and pass in all that text.

<!-- visual at 00:57 skipped: code illustration, same code as the page block "chunks = chunk_by_section(text)" below (the cell also starts with the comment "# 1. Chunk the text by section" and has no trailing comment after chunks[2]) -->

And now just to test things out and make sure I've got everything working correctly, I'll try printing out chunks at, how about, two? And I should see a printout of the table of contents.

<!-- diagram from video at 01:08 -->
*(on screen at 01:08: output of the step 1 cell ending in `chunks[2]`; one Python string, wrapped by the notebook, shown here with one list item per line)*

```text
'Table of Contents\n\n1.  Executive Summary\n2.  Table of Contents\n3.  Methodology\n4.  Section 1: Medical
Research - Understanding XDR-471 Syndrome\n5.  Section 2: Software Engineering - Project Phoenix Stability
Enhancements\n6.  Section 3: Financial Analysis - Q3 Performance and Outlook\n7.  Section 4: Scientific
Experimentation - Characterization of Material Composite XT-5\n8.  Section 5: Legal Developments - Navigating IP
Precedents and Regulatory Shifts\n9.  Section 6: Product Engineering - Finalizing Model Zircon-5
Specifications\n10. Section 7: Historical Research - Re-evaluating the Galveston Accords (1921)\n11. Section 8:
Project Management - Progress on Project Cerberus Phase 2B\n12. Section 9: Pharmaceutical Development - Compound
CTX-204b Phase IIa Update\n13. Section 10: Cybersecurity Analysis - Incident Response Report: INC-2023-Q4-011\n14.
Future Directions\n'
```

And then if I go to three, I should see the next section down, and then the next section, and so on.

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: the last line of the cell changed to `chunks[3]`; output, wrapped by the notebook)*

```text
'Methodology\n\nThe insights compiled within this Annual Interdisciplinary Research Review represent a synthesis
of findings drawn from standard departmental reporting cycles, specialized project updates, and cross-functional
review meetings conducted throughout the year. Data sources included internal project databases, laboratory
notebooks, financial reporting systems, legal case summaries, security incident logs, and minutes from dedicated
working groups. A central review committee, comprising representatives nominated by each division head, was tasked
with identifying key developments and potential cross-domain implications. This committee utilized a standardized
reporting template to capture essential details, including unique identifiers (project codes, error numbers, case
references, etc.) and progress metrics. Subsequent analysis focused on identifying thematic overlaps, shared
challenges, and opportunities for synergistic development, forming the basis of this consolidated report. The
ambiguous references employed reflect the internal context and assume reader familiarity with ongoing initiatives
and personnel.\n'
```

<!-- diagram from video at 01:15 -->
*(on screen at 01:15: the last line of the cell changed to `chunks[4]`; output, wrapped by the notebook)*

```text
'Section 1: Medical Research - Understanding XDR-471 Syndrome\n\nThis year saw significant strides in our
understanding of XDR-471 syndrome, a rare neurodegenerative condition previously hampered by diagnostic ambiguity.
The team focused on correlating clinical presentations with specific genetic markers, particularly variations
within the Gene LOC73b region. Analysis of patient cohort data (Cohort ID: XDR-EU-03) revealed a statistically
significant link between symptom severity and marker expression levels, measured via quantitative PCR assays.
Preliminary work on a novel diagnostic biomarker panel (Panel ID: XDR-BioMk-v2) shows promise, achieving >85%
sensitivity in early validation sets. However, specificity remains a challenge requiring further refinement.
Ongoing efforts under Trial ID: XDR-TR002 are exploring targeted therapeutic interventions based on these
findings. These results provide a much-needed foundation for future clinical strategies, though the resource
implications highlighted in Section 3 (Financial Analysis) may impact the pace of subsequent trial phases. The
team continues to refine diagnostic protocols based on this evolving understanding.\n'
```

Then on to step two. In step two, we're going to create an embedding for each chunk. Now, just so you know, I rewrote the embedding function slightly, so that now we can pass in either a single string or a list of strings.

<!-- diagram from video at 01:28 -->
*(on screen at 01:28: the "# Embedding Generation" cell expanded, showing the rewritten embedding function)*

```python
# Embedding Generation
def generate_embedding(chunks, model="voyage-3-large", input_type="query"):
    is_list = isinstance(chunks, list)
    input = chunks if is_list else [chunks]
    result = client.embed(input, model=model, input_type=input_type)
    return result.embeddings if is_list else result.embeddings[0]
```

And if we pass in a list of strings, it will create an embedding for each of them, and then return that as a list of embeddings. So to implement step number two, we will call generate embedding and pass in all the chunks and then assign the result to embeddings.

<!-- visual at 01:44 skipped: code illustration, same code as the page block "embeddings = generate_embedding(chunks)" below, typed under the comment "# 2. Generate embeddings for each chunk" -->

Next up in step three, we are going to create an instance of the vector store. Once the store has been created, we will then loop over all the different pairs of chunks and embeddings.

We're going to zip them together. And then as we take each pair, we're going to insert them into the store. We'll do that with a for embedding and chunk in zip embeddings and chunks. And again, for each of those different pairs of embeddings and chunks, we'll do a store add vector, put the embedding in.

And then as the second argument, we'll put in a dictionary with content of chunk.

<!-- visual at 02:19 skipped: code illustration, same code as the page block "store = VectorIndex()" below, typed under the comment "# 3. Create a vector store and add each embedding to it" -->

Now, I went over this step rather quickly. So let's do a quick aside and explain why we are looping over all these things, why we are chunking it, and why we are adding in this extra dictionary with the content of chunk. As we just discussed, eventually at some point in time, we're going to reach out to our vector database and get back a list of all the different related embeddings to the input.

<!-- visual at 02:32 skipped: transition, two slides from the previous lesson ("Add related chunks to the prompt" and "Cosine Similarity") flash by while the instructor scrolls to the slide below -->

<!-- diagram from video at 02:36 -->
```mermaid
flowchart LR
    subgraph H[" "]
        S1["Chunk source text"] ~~~ S2["Generate embeddings"] ~~~ S3["Store embeddings in vector database"] ~~~ S4["Embed user query, find closest embeddings"]
    end
    Q["[0.1, 0.89]<br/>User query"] -- "Please give us the vector that is “closest” to this one" --> VDB["Vector Database"]
    VDB --> R["[0.295, 0.955]<br/>‘Section 2: Software Engineering...’"]
```

*(on screen: the steps are chevrons in this order; there are no arrows between them)*

Now, when we get back this list right here, just getting the number by itself, just getting the embedding is not really useful to us because the embedding, it doesn't really have a lot of meaning to you and I as developers. What we really care about is the text associated with that embedding. So usually, whenever you store these different embeddings inside of your vector database, you're also going to include either the text from the chunk that the embedding was generated from, or at least the ID of the chunk, something to at least point you back to the original chunk text. So in this case, I'm going to include the original chunk text along with each embedding again, just so when we do the lookup later on and I get back the most similar chunks, I've got the actual text that I'm looking for now onto step four.

So in step four, at some point in time in the future, a user is going to ask us a question. We need to take that question and generate an embedding for it. So I'll make a user embedding by calling generate embedding. And then my question here is going to be, what did the software engineering department do last year?

<!-- visual at 03:43 skipped: code illustration, same code as the page block "user_embedding = generate_embedding(...)" below, typed under the comment "# 4. Some time later, a user will ask a question. Generate an embedding for it" -->

Finally, onto step five, where we are going to try to find some relevant documents. So I want to search the store with the embedding, and I want to find the two most relevant chunks, not just the most relevant. I want to get the two chunks that seem to be most relevant to this question right here. So for that, I'll do a results store dot search.

I'm going to pass in the user embedding. And I'm going to pass in another argument here of two, because I want to find the two most relevant chunks. And then I will print out for doc and distance in results. I'm going to print out the distance, a new line, and then the documents content.

And because each chunk here is really, really large, I'm going to print out just the first 200 characters. And then another new line like so.

<!-- visual at 04:36 skipped: code illustration, same code as the page block "results = store.search(user_embedding, 2)" below, typed under the comment "# 5. Search the store with the embedding, find the 2 most relevant chunks" -->

And I'll run this. And there's our result.

<!-- diagram from video at 04:39 -->
*(on screen at 04:39: output of the step 5 cell)*

```text
0.7108883970504518
 Section 2: Software Engineering - Project Phoenix Stability Enhancements

The Software Engineering division dedicated considerable effort to improving the stability and performance of the
core systems

0.7210594524998164
 Methodology

The insights compiled within this Annual Interdisciplinary Research Review represent a synthesis of findings drawn
from standard departmental reporting cycles, specialized project updates
```

So we get back section two as our best result. We also see the cosine distance here. So it's 0.71. And the next closest chunk is at 0.72.

And that was the methodology section. So these were the two chunks that were found most relevant for the user query that we just submitted. All right. So that is our entire RAG workflow.

Now, all this works, but there is one or two scenarios where everything doesn't quite work as expected. So there are still a couple of improvements we could add into our workflow. and let's start to discuss those in just a moment.

### Lesson notes

Download `report.zip` from the Downloads section at the end of this lesson, unzip it, and put `report.md` in the same folder as your code. The notebooks for this course aren't available here.

Now that we understand the RAG flow conceptually, let's implement it step by step. We'll walk through a complete example that demonstrates how to chunk text, generate embeddings, store them in a vector database, and perform similarity searches.

### The Five-Step RAG Implementation

Our implementation follows the same five steps we discussed previously:

1. Chunk the text by section
2. Generate embeddings for each chunk
3. Create a vector store and add each embedding to it
4. Generate an embedding for the user's question
5. Search the store to find the most relevant chunks

![The user query embedded as "0.1, 0.89" goes to the vector database, which returns the "closest" vector, "0.295, 0.955".](images/d01ad508108a.jpg)

This diagram shows how we transform user queries into embeddings and search our vector database to find the most relevant content.

### Step 1: Chunking the Text

First, we load our document and split it into manageable sections:

```python
with open("./report.md", "r") as f:
    text = f.read()

chunks = chunk_by_section(text)
chunks[2]  # Test to see the table of contents
```

We use the same `chunk_by_section` function from earlier to split our document into logical sections.

### Step 2: Generate Embeddings

Next, we create embeddings for all our chunks at once:

```python
embeddings = generate_embedding(chunks)
```

The embedding function has been updated to handle both single strings and lists of strings, making it more efficient for batch processing.

### Step 3: Store in Vector Database

Now we create our vector store and populate it with embeddings and their associated text:

```python
store = VectorIndex()

for embedding, chunk in zip(embeddings, chunks):
    store.add_vector(embedding, {"content": chunk})
```

Notice that we store both the embedding and the original text content. This is crucial because when we search later, we need to return the actual text, not just the numerical embedding values.

### Why Store the Original Text?

When we query our vector database, getting back just the embedding numbers isn't useful. We need the actual text that was used to generate those embeddings. That's why we include the original chunk text (or at least a reference to it) alongside each embedding in our database.

### Step 4: Process User Queries

When a user asks a question, we generate an embedding for their query:

```python
user_embedding = generate_embedding("What did the software engineering dept do last year?")
```

### Step 5: Find Relevant Content

Finally, we search our vector store to find the most similar chunks:

```python
results = store.search(user_embedding, 2)

for doc, distance in results:
    print(distance, "\n", doc["content"][0:200], "\n")
```

This search returns the two most relevant chunks along with their similarity scores (cosine distances).

![Notebook where step 3 adds each embedding and its chunk to the vector store, shown above; steps 4 and 5 are still comments.](images/3e38c77065e6.jpg)

The search results show us which sections of our document are most relevant to the user's question, along with similarity scores.

### Understanding the Results

When we run our example query about the software engineering department, we get back:

- **Section 2: Software Engineering** with a distance of 0.71 (closest match)
- **Methodology section** with a distance of 0.72 (second closest)

Lower distance values indicate higher similarity, so Section 2 is the most relevant to our query.

### What's Next?

This implementation works well for basic cases, but there are scenarios where it doesn't perform as expected. In the next sections, we'll explore improvements to make our RAG system more robust and accurate.

The key takeaway is that RAG is fundamentally about converting text to numbers (embeddings), storing those numbers efficiently, and then using mathematical similarity to find relevant content when users ask questions.

### Downloads

- Sample report (report.zip)Contains report.md, the fictional report this section searches.[Download](https://academy.claude.com/assets/v1/report-k0tv13nc.zip)
