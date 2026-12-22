# BM25 lexical search

> Source: https://academy.claude.com/courses/building-with-the-claude-api/bm25-lexical-search · 5 min

### Video: BM25 lexical search

We've got the first iteration of our RAG pipeline put together and everything looks good right now, but we're going to very quickly realize that, well, maybe we are not getting the best search results.

<!-- visual at 00:00 skipped: live editor, notebook `003_vectordb.ipynb` as it was left at the end of the previous video, nothing new on screen -->

Let me show you an example. If you open up the report.md file and scroll down just a little bit to the software engineering section, here it is right here, you'll notice that it has the statement of INC, which is short for incident, 2023 Q4 011. And it looks like that search term occurs three times inside of this paragraph. So here's one right here, two right there, three right here.

<!-- diagram from video at 00:26 -->
*(on screen at 00:26: editor tab `report.md`, lines 34 to 36; the instructor selects the three occurrences of INC-2023-Q4-011 one after another; the paragraph is one long line, wrapped by the editor)*

```markdown
## Section 2: Software Engineering - Project Phoenix Stability Enhancements

The Software Engineering division dedicated considerable effort to improving the stability and performance of the core systems underpinning Project Phoenix. Recurring issues, particularly `ERR_MEM_ALLOC_FAIL_0x8007000E` during peak loads and `TIMEOUT_QUERY_DB_0xDEADBEEF` affecting data retrieval operations, were prioritized, at a cost of INC-2023-Q4-011. Root cause analysis pointed towards inefficiencies in the primary data caching algorithm and suboptimal database indexing strategies. The deployment of a patch addressed the memory allocation error, resulting in a measured 40% reduction in critical failures under simulated stress tests during Q4 2024 (Test Case ID: INC-2023-Q4-011). Further refactoring of the query module, scheduled for the next release cycle, aims to resolve the timeout issue. These findings underscore the importance of robust testing protocols, especially given the dependencies identified by the Product Engineering team (Section 6). The team continues to monitor system telemetry closely for any regressions or newly emerging error patterns. During Q4 of 2024 the team also assisted with helping regarding the INC-2023-Q4-011 incident.
```

And if I continue searching throughout the document, I'll see that it is also mentioned down here inside of section 10, cybersecurity analysis.

It's mentioned inside the header and then one time inside the actual paragraph itself right there.

<!-- diagram from video at 00:38 -->
*(on screen at 00:38: `report.md`, lines 66 to 68; INC-2023-Q4-011 is selected in the heading and in the first sentence)*

```markdown
## Section 10: Cybersecurity Analysis - Incident Response Report: INC-2023-Q4-011

The Cybersecurity Operations Center successfully contained and remediated a targeted intrusion attempt tracked as `INC-2023-Q4-011`. Threat intelligence indicates the activity aligns with tactics, techniques, and procedures associated with the `ShadowNet Syndicate` threat actor group. Initial access was gained via a spear-phishing email targeting personnel within the finance department, potentially seeking data relevant to Section 3 (Financial Analysis). Endpoint detection and response (EDR) systems flagged anomalous process execution (`PID: 7812`) on workstation `WS-FIN-112`. Subsequent investigation identified malware (`SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`) attempting lateral movement towards server `SRV-FIN-03`. Containment involved isolating affected systems and blocking associated command-and-control infrastructure (IP `198.51.100.24`). Mitigation included deploying updated endpoint policies and implementing enhanced perimeter filtering (`Firewall Rule ID: FN7832`). This incident highlights the persistent threat landscape and the need for ongoing vigilance and user training, particularly concerning sensitive financial and potentially research data (e.g., Section 1, Section 9). Forensics analysis is ongoing.
```

Now, I want to try searching for this term, this incident 2023 Q4 011. And we're just going to see what happens. In other words, what search results do we actually get back using semantic search? So back inside of my notebook, I'm going to update the user query right here to be what happened with incident 2023.

<!-- diagram from video at 01:02 -->
*(on screen at 01:02: step 4 cell of `003_vectordb.ipynb` with the new query; the instructor then clicks "Run All")*

```python
# 4. Some time later, a user will ask a question. Generate an embedding for it
user_embedding = generate_embedding(
    "what happened with INC-2023-Q4-011?"
)
```

Then I'm going to rerun all cells and we'll see what result we get. All right. So take a look at this. It's a little bit surprising result.

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: output of the step 5 cell, `results = store.search(user_embedding, 2)`; the instructor selects the second result)*

```text
0.6341486450589804
 Section 10: Cybersecurity Analysis - Incident Response Report: INC-2023-Q4-011

The Cybersecurity Operations Center successfully contained and remediated a targeted intrusion attempt tracked as
`INC-2

0.8094108282203448
 Section 3: Financial Analysis - Q3 Performance and Outlook

Quarterly financial analysis revealed a complex picture. Overall group revenue saw modest growth of 3.1% year-
over-year, primarily driven by
```

We get section 10, which is good. That's definitely the result we would want to see at first in the list, because section 10 is all about this incident, but then very surprisingly, the next result is section three financial analysis. Well, if you open up section three.

Right here, you'll notice that nowhere inside of section three is that incident ever mentioned.

<!-- diagram from video at 01:30 -->
*(on screen at 01:30: `report.md`, lines 38 to 40, selected by the instructor; the paragraph is one long line, wrapped by the editor)*

```markdown
## Section 3: Financial Analysis - Q3 Performance and Outlook

Quarterly financial analysis revealed a complex picture. Overall group revenue saw modest growth of 3.1% year-over-year, primarily driven by strong performance in the primary subsidiary's established markets. However, the emerging markets division experienced a slight contraction (-1.5%), attributed to increased competitive pressure and unfavorable currency fluctuations. Margin erosion was observed across several key product lines, linked to rising input costs and supply chain disruptions. Project Hercules, aimed at optimizing operational expenditures, yielded initial savings, but these were insufficient to fully offset the margin pressure. Investment in R&D initiatives, including those detailed in Section 9 (Pharmaceutical Development) and Section 4 (Scientific Experimentation), remained stable but faces potential review in light of these pressures. The team recommends a cautious outlook, emphasizing cost control and strategic resource allocation to protect core profitability while sustaining critical innovation pipelines. Further analysis is underway to model different investment scenarios.
```

So we are getting some output from our semantic search. That is a little bit surprising here.

<!-- diagram from video at 01:39 -->
*(on screen at 01:39: slide with the user's question on top and two columns of black cards, "Results we want" and "Results we got"; the incident ID is bold white in the cards)*

```text
User’s Question: What happened with INC-2023-Q4-011?

Results we want

## Section 10: Cybersecurity Analysis - Incident Response Report: INC-2023-Q4-011
The Cybersecurity Operations Center successfully … tracked as `INC-2023-Q4-011`.

## Section 2: Software Engineering
The Software Engineering division … at a cost of INC-2023-Q4-011.
Root cause analysis … during Q4 2024 (Test Case ID: INC-2023-Q4-011).
Further refactoring … regarding the INC-2023-Q4-011 incident.

Results we got

## Section 10: Cybersecurity Analysis - Incident Response Report: INC-2023-Q4-011
The Cybersecurity Operations Center successfully … tracked as `INC-2023-Q4-011`.

## Section 3: Financial Analysis - Q3 Performance and Outlook
Quarterly financial analysis revealed a complex picture…
```

What we really want to get back was section 10 and then section two.

But what we got was section 10. And then unfortunately, section three and section three appears to be completely irrelevant when it comes to investigating this incident. So even though the semantic search technique we put together is really fantastic and it's going to work well, a lot of the time, there are these corner cases where it really just doesn't quite work as expected. So let's take a look at a technique we can use to improve our search results and hopefully get the results we want, which is section 10 and then section two.

All right. So here's the general strategy we are going to use.

<!-- diagram from video at 02:17 -->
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

Whenever a user asks a question, we're going to feed that question into our semantic search side of the equation, which is generating those embeddings and using the vector database. But then in parallel, at the same time, we're also going to implement a separate lexical search system.

Now lexical search is more like classic text search, where we are going to break down the user's question into individual words, and then trying to find chunks of text that seem to include those words. Once we go through the search process in both different systems, we'll get two sets of results, and then we will merge the results together. And the hope here is that we'll get a little bit better balance of search results, where we get both the kind of semantic aspect and the plain text search aspect included in one result set.

<!-- visual at 02:57 skipped: slide illustration "Results we want / Results we got" shown again, same content as at 01:39 -->

So hopefully we will eventually get a result that looks like this over here.

Now to implement this lexical search, there are a tremendous number of methods for implementing a text search, but a very common method that you're going to see used in RAG pipelines, like the one we are building right now, is a technique referred to as BM25.

<!-- diagram from video at 03:11 -->
```mermaid
flowchart LR
    subgraph T["Lexical Search: BM25"]
        B1["Many methods for implementing text search, but BM25 is commonly used in RAG pipelines."]
        B2["BM25 = Best Match 25. The ‘25’ means this was the 25th variation of a formula developed by the original creators."]
    end
    subgraph P[" "]
        direction TB
        S1["Tokenize user query"] ~~~ S2["See how often each term occurs across all documents"] ~~~ S3["Terms used less frequently are given more importance"] ~~~ S4["Find the text chunk that uses the higher weighted terms more often"]
    end
```

*(on screen: the steps are stacked boxes with one arrow running down beside them, first to last; there are no arrows between consecutive boxes)*

Now this is short for best match 25. In the rest of this video, I'm going to give you a high level overview of how this algorithm works, and we're going to take a look at a notebook that actually implements BM25. So we'll be able to play around with it directly and see what kind of search results we get.

So here's the general idea behind the BM25 algorithm.

<!-- diagram from video at 03:43 -->
```mermaid
flowchart TB
    subgraph ST1["Tokenize user query"]
        UQ["User’s Question<br/>a INC-2023-Q4-011"] --> TK["a<br/>INC-2023-Q4-011"]
    end
    subgraph ST2["See how often each term occurs across all documents"]
        subgraph DOCS[" "]
            C1["A new incident named INC-2023-Q4-011 was found to have large impacts on a portion of our infra."]
            C2["Financial analysis revealed a complex picture. A more dedicated report will be required to get a better idea of the impact."]
        end
        DOCS --> F["Term: a, Frequency: 5<br/>Term: INC-2023-Q4-011, Frequency: 1"]
    end
    subgraph ST3["Terms used less frequently are given more importance"]
        I["Term: a, Frequency: 5, Importance: LOW<br/>Term: INC-2023-Q4-011, Frequency: 1, Importance: HIGH"]
    end
    subgraph ST4["Find the text chunk that uses the higher weighted terms more often"]
        C3["A new incident named INC-2023-Q4-011 was found to have large impacts on a portion of our infra."]
        N["Contains more instances of the higher-weighted terms"]
    end
    ST1 ~~~ ST2 ~~~ ST3 ~~~ ST4
```

*(on screen: the steps are stacked boxes with one arrow running down beside them, first to last; there are no arrows between consecutive boxes)*

Now again, I'm going to give you a high level overview, and I'm going to leave out a couple of smaller steps just to simplify things and make it easier to understand. Everything is going to begin with us receiving a user's query, and let's imagine in this case, they put in a search string like this right here, just A, so the word A, and then incident 2023 Q4 011. In step one, we're going to tokenize the user's query, and that means we're going to break it up into separate chunks.

There are different ways in which we can tokenize a user's query, but for right now, we're going to use a very simple method, which is to just remove punctuation and break up all terms based upon spaces. So in this case, I would end up with separate search query terms of A, and then incident 2023. Next, we're going to see how often each of these different search terms occurs across all of our different documents, or in our case, really text chunks. So let's imagine that we only have two text chunks in this scenario.

So we're going to see how often the word A and the word incident blah, blah, blah occurs across each of these chunks. And it looks like this first chunk right here has A right there, A right there, and then the second one has A, A, A. So in total, I would count all those up, and I would have five A's, and then I would see how often I have incident 2023. It looks like there's only one right here.

So I'd end up with a frequency of one. Next up, we're going to assign a relative importance to each term based upon its usage frequency. So in the case of the word A, it was used five times, and because it was used rather often, we're going to say this term is not super important because it is used all the place across all of our different documents, or again, our case, our text chunks. But incident 2023, that was used very infrequently, which means it is probably going to be of greater search importance.

Then finally, in the last step, we're going to find the text chunk that uses the higher weighted terms more often. So in this case, the first text chunk right here, it only has two A's, whereas the second one has three A's, but A's are not super important because they're used rather frequently across all of our different chunks. However, text chunk one uses incident 2023 one time, and that is a highly weighted term. It's a really important term.

So in this case, we would say, this is probably our best text chunk, and we would want to return this as a prime search result. Now, again, to see all this in action, let's take a look at a quick Jupyter notebook. So back inside of my editor, I'm going to find a new notebook. This one is called 004 underscore BM25.

<!-- diagram from video at 06:10 -->
*(on screen at 06:10: notebook `004_bm25.ipynb`, first cell)*

```python
# Chunk by section
import re


def chunk_by_section(document_text):
    pattern = r"\n## "
    return re.split(pattern, document_text)
```

Again, at the top, I've got some code relating to chunking by section. I then got a basic implementation of BM25 in the form of this class called BM25 index.

<!-- diagram from video at 06:19 -->
*(on screen at 06:19: second cell of `004_bm25.ipynb`; only these first lines are visible before the cell is collapsed)*

```python
# BM25Index implementation
import math
from collections import Counter
from typing import Callable, Optional, Any, List, Dict, Tuple


class BM25Index:
    def __init__(
        self,
        k1: float = 1.5,
        b: float = 0.75,
        tokenizer: Optional[Callable[[str], List[str]]] = None,
    ):
        self.documents: List[Dict[str, Any]] = []
        self._corpus_tokens: List[List[str]] = []
        self._doc_len: List[int] = []
        self._doc_freqs: Dict[str, int] = {}
        self._avg_doc_len: float = 0.0
        self._idf: Dict[str, float] = {}
        self._index_built: bool = False
```

So I'm going to collapse that cell, make sure I run it. I'm then going to read the contents of our report file.

And then we're going to go through three separate steps here.

<!-- diagram from video at 06:32 -->
*(on screen at 06:32: the rest of `004_bm25.ipynb` with the first two cells collapsed; the last three cells hold only a comment each)*

```python
# Chunk by section
# BM25Index implementation

with open("./report.md", "r") as f:
    text = f.read()

# 1. Chunk the text by section

# 2. Create a BM25 store and add each chunk to it

# 3. Search the store
```

We're going to first chunk the text by section. We're going to create a BM25 index store, and we're going to add each text chunk to it. And then we're going to attempt to search the store.

And once again, our hope here is that we're going to maybe get some search results that look a little bit closer to this.

<!-- visual at 06:45 skipped: transition back to the slides, the BM25 steps slide and the strategy diagram flash by, then the slide illustration "Results we want / Results we got" stays on screen, all shown before -->

Maybe not exactly these results, but I definitely want to see the sections that use incident 2023 before I ever see some results that don't include that search term at all. So let's see how we do. Okay, let's take care of step one here.

We need to chunk the text by section. So we've gone over this a couple times now. We'll say chunks is chunk by section with text. Next up, I'm going to create a store, and I'm going to loop over all my chunks and add them in as documents to the store.

So I'll say for chunk in chunks, store, add document, and I'll pass in a dictionary with a content of chunk. I'm going to run that. And now finally, I'm going to search over the store. I'll say store, search, and I'll use that same term that I used in the previous notebook that did not give us the very good result.

So I'll ask what happened with incident 2023 Q4 0 1 1. And I'm going to ask for the first three search results. And then I'm going to print up the results very nicely just so we can interpret them really well. Let's say for doc distance in results, and I'll print out the distance, a new line, doc with content.

And again, I'm only going to print out the first 200 lines. And then how about a new line, a couple of separators, and another new line.

<!-- diagram from video at 08:19 -->
*(on screen at 08:19: the three finished cells of `004_bm25.ipynb`)*

```python
# 1. Chunk the text by section
chunks = chunk_by_section(text)
```

```python
# 2. Create a BM25 store and add each chunk to it
store = BM25Index()

for chunk in chunks:
    store.add_document({"content": chunk})
```

```python
# 3. Search the store
results = store.search("What happened with INC-2023-Q4-011?", 3)

for doc, distance in results:
    print(distance, "\n", doc["content"][0:200],"\n----\n")
```

I'm going to run this, and we'll see what we get.

<!-- diagram from video at 08:22 -->
*(on screen at 08:22: output of the step 3 cell; the end of the third excerpt is cut off by the window edge)*

```text
0.2713100078774988
 Section 2: Software Engineering - Project Phoenix Stability Enhancements

The Software Engineering division dedicated considerable effort to improving the stability and performance of the
core systems
----

0.33172619481009574
 Section 10: Cybersecurity Analysis - Incident Response Report: INC-2023-Q4-011

The Cybersecurity Operations Center successfully contained and remediated a targeted intrusion attempt tracked as
`INC-2
----

0.9391180106840461
 Methodology

The insights compiled within this Annual Interdisciplinary Research Review represent a synthesis of findings drawn
```

All right.

So that's a much better search result than what we had before. Now I'm going to see software engineering first, and then cybersecurity after that, and then methodology down here. So now I am actually prioritizing the sections that use the most important search term inside of my query, which was the incident 2023. And you'll notice that I don't really have quite as much importance around the other terms, like what happened with.

Those aren't quite as important terms, and they might be used several times inside of the original report, so I would not weigh those as heavily in the output results. But this incident 2023, that's a very rare term inside of a report, so it should definitely have a much higher weighting. And we can see that reflected very clearly inside of our search results. All right.

So now, at this point in time, we have two separate search systems.

<!-- visual at 09:05 skipped: slide illustration, the same diagram as at 02:17 (the instructor selects the "Lexical Search" box) -->

We have semantic search put together, and we have this kind of more lexical, a little bit more classic text search system. And you might notice that in the implementation of these two stores, back up here in the cell right here, I put them together with a rather similar API. They both have a add document function, and they both have a search function.

<!-- diagram from video at 09:25 -->
*(on screen at 09:25: the "# BM25Index implementation" cell expanded again and scrolled to `add_document`)*

```python
    def add_document(self, document: Dict[str, Any]):
        if not isinstance(document, dict):
            raise TypeError("Document must be a dictionary.")
        if "content" not in document:
            raise ValueError(
                "Document dictionary must contain a 'content' key."
            )

        content = document.get("content", "")
        if not isinstance(content, str):
            raise TypeError("Document 'content' must be a string.")

        doc_tokens = self._tokenizer(content)

        self.documents.append(document)
        self._corpus_tokens.append(doc_tokens)
        self._update_stats_add(doc_tokens)
```

Down here as well. So now that we have these two separate search systems, one which implements semantic search, and one which implements lexical search, we're going to come back in the next video, and we're going to merge these two search systems together.

<!-- diagram from video at 09:29 -->
*(on screen at 09:29: the same cell scrolled further to `search`; the method continues below the window edge)*

```python
    def search(
        self,
        query_text: str,
        k: int = 1,
        score_normalization_factor: float = 0.1,
    ) -> List[Tuple[Dict[str, Any], float]]:
        if not self.documents:
            return []

        if not isinstance(query_text, str):
            raise TypeError("Query text must be a string.")

        if k <= 0:
            raise ValueError("k must be a positive integer.")
```

Whenever a user submits a query, we're going to forward it off to both of these different search systems. We're going to get back a set of results from both, and we're going to merge those results together.

And hopefully, we'll have all the best outcomes of semantic search, along with some of the more classic results of lexical search. as well.

### Lesson notes

The notebooks for this course aren't available here.

When building RAG pipelines, you'll quickly discover that semantic search alone doesn't always return the best results. Sometimes you need exact term matches that semantic search might miss. The solution is to combine semantic search with lexical search using a technique called BM25.

### The Problem with Semantic Search Alone

Let's say you're searching for a specific incident ID like "INC-2023-Q4-011" in a document. While semantic search excels at understanding context and meaning, it might return sections that are semantically related but don't actually contain the exact term you're looking for.

![A user question goes to both semantic search, with embeddings and a vector database, and lexical search, then results merge.](images/70c28e6ea41e.jpg)

In the example above, semantic search returned the cybersecurity section (which does contain the incident ID) but also returned a financial analysis section that doesn't mention the incident at all. This happens because semantic search focuses on conceptual similarity rather than exact term matching.

### Hybrid Search Strategy

The solution is to run both semantic and lexical searches in parallel, then merge the results. This gives you the best of both worlds:

![A user question goes to both semantic search, with embeddings and a vector database, and lexical search, then results merge.](images/0ec069929590.jpg)

- **Semantic search** finds conceptually related content using embeddings
- **Lexical search** finds exact term matches using classic text search
- **Merged results** combine both approaches for better accuracy

### How BM25 Works

BM25 (Best Match 25) is a popular algorithm for lexical search in RAG systems. Here's how it processes a search query:

![Diagram of the four BM25 steps for the query "a INC-2023-Q4-011", described step by step below.](images/a9bade45bcf8.jpg)

**Step 1: Tokenize the query** 
Break the user's question into individual terms. For example, "a INC-2023-Q4-011" becomes ["a", "INC-2023-Q4-011"].

**Step 2: Count term frequency** 
See how often each term appears across all your documents. Common words like "a" might appear 5 times, while specific terms like "INC-2023-Q4-011" might appear only once.

**Step 3: Weight terms by importance** 
Terms that appear less frequently get higher importance scores. The word "a" gets low importance because it's common, while "INC-2023-Q4-011" gets high importance because it's rare.

**Step 4: Find best matches** 
Return documents that contain more instances of the higher-weighted terms.

### Implementing BM25 Search

Here's how to set up a basic BM25 search system:

```python
# 1. Chunk your text by sections
chunks = chunk_by_section(text)

# 2. Create a BM25 store and add documents
store = BM25Index()
for chunk in chunks:
    store.add_document({"content": chunk})

# 3. Search the store
results = store.search("What happened with INC-2023-Q4-011?", 3)

# Print results
for doc, distance in results:
    print(distance, "\n", doc["content"][:200], "\n----\n")
```

When you run this search, you'll get much better results than semantic search alone. The BM25 algorithm prioritizes sections that actually contain your specific search terms, especially rare terms like incident IDs.

![BM25 search output listing Software Engineering at about 0.27, Cybersecurity Analysis at 0.33 and Methodology at 0.94.](images/564b141a17bd.jpg)

Notice how the results now properly prioritize the Software Engineering section and Cybersecurity section - both of which actually contain the incident ID you're searching for.

### Why This Works Better

BM25 excels at finding exact matches because it:

- Gives higher weight to rare, specific terms
- Ignores common words that don't add search value
- Focuses on term frequency rather than semantic meaning
- Works especially well for technical terms, IDs, and specific phrases

The key insight is that both search methods have complementary strengths. Semantic search understands context and meaning, while lexical search ensures you don't miss exact term matches. By combining them, you create a more robust search system that handles both conceptual queries and specific lookups effectively.

In the next step, you'll learn how to merge results from both search systems to create a unified hybrid search experience.
