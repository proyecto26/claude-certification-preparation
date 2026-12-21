# A multi-search RAG pipeline

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/a-multi-search-rag-pipeline · 7 min

### Video: A multi-search RAG pipeline

We now have an implementation for semantic search and an implementation for lexical search.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart TB
    Q["User’s Question<br/>What happened with INC-2023-Q4-011?"]
    Q --- S["Semantic Search<br/>(Embeddings + Vector DB)"]
    Q --- L["Lexical Search<br/>(Classic text search)"]
    S --- R1["Results"]
    L --- R2["Results"]
    R1 --- M["Merge results"]
    R2 --- M
```

So now we need to wire these things up together. Let me show you how we're going to do that. The first thing to notice is that the implementation for both these searching functionalities have the almost exact same public API.

<!-- diagram from video at 00:10 -->
*(on screen at 00:10: slide with two side-by-side tables, "VectorIndex" under the header "Semantic Search (Embeddings + Vector DB)" and "BM25Index" under the header "Lexical Search (Classic text search)"; both tables have the same rows)*

| Method | Description |
| --- | --- |
| add_document() | Add a document (text chunk) to the index |
| search() | Returns documents (text chunks) and scores related to an input query |

So we have a vector index class on the left-hand side that has methods like add document and search, and we have almost identical methods inside of our BM25 index as well. So to connect these two things together into a single search pipeline, we're going to wrap them up inside of a new class that we will call retriever.

<!-- diagram from video at 00:30 -->
```mermaid
flowchart TB
    Q["User’s Question<br/>What happened with INC-2023-Q4-011?"] --> RT
    subgraph RT["Retriever<br/>Class that wraps up the VectorIndex and BM25Index"]
        V["VectorIndex"] --- R1["Results"]
        B["BM25Index"] --- R2["Results"]
        R1 --- M["Merge results"]
        R2 --- M
    end
```

This retriever is going to receive a user's question and then forward it on to the search methods of vector index and BM25 index.

The retriever will then receive the results from both them and figure out some way of actually merging the results together. Now it turns out that the merge operation is actually a little bit tricky. So I want to go into a little bit of detail on how you can merge results that are coming out of these different search methodologies. To combine the results together, we're going to use a technique known as reciprocal rank fusion.

<!-- diagram from video at 00:59 -->
*(on screen at 00:59: slide "Reciprocal Rank Fusion", subtitle "Combine outputs based upon the reciprocal rank of each text chunk"; an arrow leads from a "VectorIndex" header to the first table and from a "BM25Index" header to the second)*

| Rank | Text Chunk | Score |
| --- | --- | --- |
| 1 | Section 2: Software Engineering... | 0.234 |
| 2 | Section 7: Historical Research... | 0.913 |
| 3 | Section 6: Product Engineering | 1.327 |

| Rank | Text Chunk | Score |
| --- | --- | --- |
| 1 | Section 6: Product Engineering | 0.184 |
| 2 | Section 2: Software Engineering... | 0.414 |
| 3 | Section 7: Historical Research... | 0.781 |

The easiest way to understand this technique is to go through an example. So let's do that right now. Let's imagine that we run a search on the vector index and we get outputs of section 2, 7, and then 6. And then we do the same exact search on BM25 and we get 6, 2, and 7.

So now we need to take these two lists of results and combine them together in some way. To do so, I'm going to take all the search results and put them together on a single table, like so.

<!-- diagram from video at 01:27 -->
*(on screen at 01:27: the two result lists, now without the Score column, each with an arrow down into this combined table)*

| Text Chunk | Rank From Vector Index | Rank from BM25 Index |
| --- | --- | --- |
| Section 2: Software Engineering... | 1 | 2 |
| Section 7: Historical Research... | 2 | 3 |
| Section 6: Product Engineering... | 3 | 1 |

So now I've got text chunk 2, 7, and 6, and I've recorded the rank from the vector index output and the rank from the BM25 index output. And to be clear, when I'm talking about rank, I just mean kind of search output position.

So rank 1, 2, 3, rank 1, 2, 3. I'm just kind of putting those same exact numbers on this chart down here. Once I have all those ranks in place, I'm then going to apply a formula. Here's the exact formula right here, and I know it looks really terrible, but don't worry, it's not as complicated as it looks.

<!-- diagram from video at 01:53 -->
*(on screen at 01:53: slide with the formula RRF_score(d) = Σ from i=1 to n of 1 / (k + rank_i(d)), the note "k is a constant, 60 is often used, but going to use 1 here for clearer results", this table, and the caption "Higher score = more relevant text chunk")*

| Text Chunk | Rank From Vector | Rank from BM25 | Score |
| --- | --- | --- | --- |
| Section 2: Software Engineering... | 1 | 2 | 1.0 / (1 + 1) + 1.0 / (1 + 2) = 0.833 |
| Section 7: Historical Research... | 2 | 3 | 1.0 / (1 + 2) + 1.0 / (1 + 3) = 0.583 |
| Section 6: Product Engineering... | 3 | 1 | 1.0 / (1 + 3) + 1.0 / (1 + 1) = 0.75 |

Here's how it works. For every rank column we have, so like that column right there and that column right there, we're going to write out a separate term. So here's the term for the first column. Here's the term for the second column.

In the first term, we're going to write out 1 over 1 plus whatever number is right there. So we end up with 1 over 1 plus 1. And then the second term will be 1 over 1 plus whatever number is right there. So 1 over 1 plus 2.

Once we have calculated the score for each text chunk, we're then going to sort the table based upon the score, from greatest to least. So we would end up with something like this.

<!-- diagram from video at 02:33 -->
*(on screen at 02:33: the same slide, rows sorted by score and a "Final Rank" column added)*

| Text Chunk | Rank From Vector | Rank from BM25 | Score | Final Rank |
| --- | --- | --- | --- | --- |
| Section 2: Software Engineering... | 1 | 2 | 1.0 / (1 + 1) + 1.0 / (1 + 2) = 0.833 | 1 |
| Section 6: Product Engineering... | 3 | 1 | 1.0 / (1 + 3) + 1.0 / (1 + 1) = 0.75 | 2 |
| Section 7: Historical Research... | 2 | 3 | 1.0 / (1 + 2) + 1.0 / (1 + 3) = 0.583 | 3 |

So we would end up with text chunk for section 2 as being the most relevant search result. Section 6 would be the second most, and section 7 would be the least relevant.

And this kind of makes sense. We can kind of visually confirm that these outputs make sense if you just look at the individual rank outputs from each search methodology. So section 2 was rank 1 and 2. That means, hey, in general, it's trending up towards the top.

Section 6 is 1 and 3. That's kind of like in the middle. It has a good score and a bad score. And then section 7 is 2 and 3.

And so it trends down towards the bottom. So with a visual inspection, the results, I think, do make a decent amount of sense. All right, so now that we understand how we're going to combine the results together, let's go back over to our Jupyter notebook, and we're going to take a look at a sample implementation of a retriever class and a sample implementation of merging the results.

<!-- visual at 03:22 skipped: transition, the merged-ranks slide and the Retriever slide flash by before the cut to the editor -->

Okay, so back over here, I move on to the next notebook, which is 005 hybrid.

<!-- diagram from video at 03:30 -->
*(on screen at 03:30: notebook `005_hybrid.ipynb`; five collapsed cells, then the start of the cell "# Retriever implementation")*

```python
# Client Setup
# Chunk by section
# Embedding Generation
# Vector Database implementation
# BM25 implementation

# Retriever implementation
from typing import Any, List, Dict, Tuple, Protocol


class SearchIndex(Protocol):
    def add_document(self, document: Dict[str, Any]) -> None: ...

    def search(
        self, query: Any, k: int = 1
    ) -> List[Tuple[Dict[str, Any], float]]: ...
```

Once again, there's a lot of setup up here. So I've got the vector database implementation, the BM25 implementation, and now I've added in a implementation for the retriever class as well.

<!-- code from video at 03:44 -->
*(on screen at 03:44: the notebook cell scrolled to `class Retriever`; `add_document` is selected. The on-screen `__init__` has type hints and a guard that the page block below leaves out)*

```python
class Retriever:
    def __init__(self, *indexes: SearchIndex):
        if len(indexes) == 0:
            raise ValueError("At least one index must be provided")
        self._indexes = list(indexes)

    def add_document(self, document: Dict[str, Any]):
        for index in self._indexes:
            index.add_document(document)
```

The retriever has method of add document, and if you call add document, it's just going to take whatever document you pass in and pass it off to each of the different indexes that are contained inside the retriever. So in our case, our indexes are the vector index and the BM25 index.

<!-- visual at 03:57 skipped: slide illustration, the Retriever diagram from 00:30 flashes back with the "VectorIndex" box selected -->

Then the retriever also has a search function.

<!-- diagram from video at 04:00 -->
*(on screen at 04:00: the real `search` method of `Retriever` in the notebook; the page block below shows only a commented outline of it)*

```python
    def search(
        self, query_text: str, k: int = 1, k_rrf: int = 60
    ) -> List[Tuple[Dict[str, Any], float]]:
        if not isinstance(query_text, str):
            raise TypeError("Query text must be a string.")
        if k <= 0:
            raise ValueError("k must be a positive integer.")
        if k_rrf < 0:
            raise ValueError("k_rrf must be non-negative.")

        all_results = [
            index.search(query_text, k=k * 5) for index in self._indexes
        ]
```

If you pass in some query text to it, that query text will be passed off to each of the different indexes that are contained inside the retriever. We then take all the results that come back and combine them together. So here's the merge logic that implements that reciprocal rank fusion.

<!-- diagram from video at 04:14 -->
*(on screen at 04:14: `search` continued; the method goes on below the window edge and is not scrolled further)*

```python
        doc_ranks = {}
        for idx, results in enumerate(all_results):
            for rank, (doc, _) in enumerate(results):
                doc_id = id(doc)
                if doc_id not in doc_ranks:
                    doc_ranks[doc_id] = {
                        "doc_obj": doc,
                        "ranks": [float("inf")] * len(self._indexes),
                    }
                doc_ranks[doc_id]["ranks"][idx] = rank + 1

        def calc_rrf_score(ranks: List[float]) -> float:
            return sum(1.0 / (k_rrf + r) for r in ranks if r != float("inf"))

        scored_docs: List[Tuple[Dict[str, Any], float]] = [
            (ranks["doc_obj"], calc_rrf_score(ranks["ranks"]))
            for ranks in doc_ranks.values()
        ]

        filtered_docs = [
            (doc, score) for doc, score in scored_docs if score > 0
        ]
```

All right, so time to do a little test here. Now, I want you to recall what led us down this entire path was back on our vector database implementation.

<!-- visual at 04:29 skipped: live editor, notebook `003_vectordb.ipynb` from the earlier lesson with the query "what happened with INC-2023-Q4-011?" and its output (Section 10, then Section 3), nothing new -->

So this notebook over here, we found that if we search for something like what happened with incident 2023, we got back some unexpected results where we had section 10, which was good as the first result.

And then section three was the second result. And that was really unexpected. We want that second result to be software engineering. So when we now run this hybrid approach that combines together multiple different indexes, my hope is that we're going to get first section 10 and then whatever section the software engineering one is.

I think it's section two. So let's test this out inside of our new notebook.

<!-- diagram from video at 05:00 -->
*(on screen at 05:00: the cells of `005_hybrid.ipynb` below the Retriever implementation, already run)*

```python
# Chunk source text by section
with open("./report.md", "r") as f:
    text = f.read()

chunks = chunk_by_section(text)

# Create a vector index, a bm25 index, then use them to create a Retriever
vector_index = VectorIndex(embedding_fn=generate_embedding)
bm25_index = BM25Index()

retriever = Retriever(bm25_index, vector_index)

# Add all chunks to the retriever, which internally passes them along to both indexes
for chunk in chunks:
    retriever.add_document({"content": chunk})
```

I'm going to go down to the bottom and I'll do a results is retriever search. What happened with incident 2023 Q4 0 1 1 1.

And I'm going to get the first three search results. And then once again, I'm going to print them all out like so. And I'll do the score, a new line, the content of the document, but just the first 200 lines. And then just a little separator between each chunk.

<!-- diagram from video at 05:36 -->
*(on screen at 05:36: the new last cell of `005_hybrid.ipynb`)*

```python
results = retriever.search("what happened with INC-2023-Q4-011?", 3)

for doc, score in results:
    print(score, "\n", doc["content"][0:200], "\n---\n")
```

So I'm going to run this and now we get a, some much better search results than what we had before.

<!-- diagram from video at 05:40 -->
*(on screen at 05:40: output of that cell)*

```text
0.03252247488101534
 Section 10: Cybersecurity Analysis - Incident Response Report: INC-2023-Q4-011

The Cybersecurity Operations Center successfully contained and remediated a targeted intrusion attempt tracked as
`INC-2
---

0.032018442622950824
 Section 2: Software Engineering - Project Phoenix Stability Enhancements

The Software Engineering division dedicated considerable effort to improving the stability and performance of the
core systems
---

0.030798389007344232
 Section 5: Legal Developments - Navigating IP Precedents and Regulatory Shifts

The Legal department actively monitored and responded to several key developments this year. The ruling in
_Synergy Dyna
---
```

So I've got section 10 and then section two, exactly what we wanted. And then section five, but that one's not super relevant here. So we now have a much better output by combining together these two different search techniques.

<!-- visual at 05:55 skipped: slide illustration, the Retriever diagram from 00:30 shown again -->

And the nice thing about this is we were able to author each of these indexes kind of in isolation. They're their own separate classes. And because we made each implementation have the same exact API with that search function and the add document function, we were able to easily wrap them up into this larger retriever class. So if we wanted to, we could absolutely add in some additional search index here that maybe implements some other completely different searching functionality.

<!-- diagram from video at 06:19 -->
```mermaid
flowchart TB
    Q["User’s Question<br/>What happened with INC-2023-Q4-011?"] --> RT
    subgraph RT["Retriever<br/>Class that wraps up the VectorIndex and BM25Index"]
        V["VectorIndex"] --- R1["Results"]
        B["BM25Index"] --- R2["Results"]
        X["???Index"] --- R3["Results"]
        R1 --- M["Merge results"]
        R2 --- M
    end
```

And as long as it has that search function and the add document function, we can very easily add it, have it generate some results and then merge the results along with the results coming from the other search method. So let's say this is a good success, but we're not quite done yet. There's still some other techniques that we're going to go over to improve the accuracy of our RAG pipeline.

### Lesson notes

The notebooks for this course aren't available here.

When you have both semantic search (vector embeddings) and lexical search (BM25) working independently, the next step is combining them into a unified search pipeline. This hybrid approach leverages the strengths of both methods to deliver more accurate results.

![The user question about INC-2023-Q4-011 runs through semantic and lexical search in parallel, then their results merge.](images/961cd9717345.png)

### Building a Unified Interface

Both search implementations share nearly identical APIs - they both have `add_document()` and `search()` methods. This consistency makes it straightforward to wrap them in a single `Retriever` class that coordinates between the two approaches.

![VectorIndex and BM25Index each have add_document, which adds a text chunk, and "search", which returns chunks and scores.](images/3fbfcb27eda1.png)

The Retriever acts as a coordinator that:

- Receives a user's question
- Forwards it to both the VectorIndex and BM25Index
- Collects results from both systems
- Merges the results using a ranking algorithm

![Diagram of the Retriever: a user question goes to both the VectorIndex and the BM25Index, whose results are merged.](images/1aae9ddbb178.png)

### Reciprocal Rank Fusion

The challenge lies in merging results from different search methods. Each system returns results with different scoring mechanisms, so you can't simply combine scores directly. Instead, we use a technique called Reciprocal Rank Fusion (RRF).

![VectorIndex and BM25Index result tables for the example below, each with a score column, such as 0.234 and 0.184 at rank 1.](images/109886b19d3a.png)

Here's how RRF works with a practical example. Suppose your VectorIndex returns results ranked as: Section 2, Section 7, Section 6. Meanwhile, your BM25Index returns: Section 6, Section 2, Section 7.

![The ranked results from VectorIndex and BM25Index combined into one table of each text chunk's rank from both indexes.](images/938a17fa4ecc.png)

To merge these results, you create a combined table showing each text chunk's rank from both systems:

![Table of each section's ranks from vector and BM25 with its RRF score, noting a higher score means a more relevant chunk.](images/93f690ee13cd.png)

The RRF formula calculates a score for each document:

```
RRF_score(d) = Σ(1 / (k + rank_i(d)))
```



Where `k` is a constant (typically 60, though 1 works well for clearer results) and `rank_i(d)` is the rank of document `d` in the i-th ranking system.

![Reciprocal Rank Fusion formula and a table of three sections' vector and BM25 ranks and score, where higher is more relevant.](images/e032f4493403.png)

For each text chunk, you calculate:

- Section 2: 1.0/(1+1) + 1.0/(1+2) = 0.833
- Section 7: 1.0/(1+2) + 1.0/(1+3) = 0.583
- Section 6: 1.0/(1+3) + 1.0/(1+1) = 0.75

After sorting by score, the final ranking becomes: Section 2 (first), Section 6 (second), Section 7 (third).

![Table of each text chunk's rank from vector, rank from BM25, score and final rank, where a higher score is more relevant.](images/ed4b19393443.png)

### Implementation

The Retriever class implementation is straightforward:

```python
class Retriever:
    def __init__(self, *indexes):
        self._indexes = list(indexes)
    
    def add_document(self, document):
        for index in self._indexes:
            index.add_document(document)
    
    def search(self, query_text, k=1, k_rrf=60):
        # Get results from all indexes
        all_results = []
        for idx, results in enumerate(all_results):
            for rank, (doc, _) in enumerate(results):
                # Track document ranks across systems
                # Apply RRF formula
                # Return merged, sorted results
```

![Retriever class in a notebook that raises errors for no indexes, non-string query text, non-positive k and negative k_rrf.](images/67939ad6d66d.png)

The key insight is that the RRF algorithm creates a unified ranking by considering how well each document performs across all search systems, rather than relying on any single scoring method.

### Testing the Hybrid Approach

When testing with a query like "what happened with INC-2023-Q4-011?", the hybrid approach delivers significantly better results than either method alone. Instead of getting unexpected results from pure vector search, you now get the most relevant cybersecurity incident report first, followed by related software engineering content.

![Notebook output: Section 10 Cybersecurity Analysis scores about 0.0325, Section 2 about 0.0320, Section 5 about 0.0308.](images/99e48f9eae84.png)

### Extensibility

The beauty of this design is its modularity. Since each search index implements the same interface (`add_document()` and `search()`), you can easily add new search methodologies to the system. Whether it's a different embedding model, a specialized domain search, or any other retrieval technique, as long as it follows the established API, it integrates seamlessly into the hybrid pipeline.

![Retriever sends the question to VectorIndex, BM25Index and a third box labeled ???Index, then merges the two result sets.](images/0732ae059a29.png)

This hybrid search approach represents a significant improvement in retrieval accuracy by combining the semantic understanding of vector search with the precise keyword matching of lexical search, all unified through the mathematically sound RRF ranking algorithm.
