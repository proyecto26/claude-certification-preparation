# The full RAG flow

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/the-full-rag-flow · 4 min

### Video: The full RAG flow

At this point in the module, I've given you a high-level overview of how the RAG pipeline works.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: the slide "Text Embeddings" from the previous lesson, shown during the introduction)*

```mermaid
flowchart TB
    T["Text Embeddings<br/>Each number is a “score” of some quality of the input text.<br/>We don’t know precisely what each number represents."]
    L1["How “happy” the text is"] --> N1
    L3["How much the text is talking about oceans"] --> N3
    L5["How much the text is referring to driving"] --> N5
    subgraph V["[0.279, -0.05, -0.009, 0.143, -0.229, 0.411, …]"]
        N1["0.279"]
        N2["-0.05"]
        N3["-0.009"]
        N4["0.143"]
        N5["-0.229"]
        N6["0.411"]
    end
    L2["How much the text is talking about fruit"] --> N2
    L4["How “formal” the text is"] --> N4
```

We've spoken a little bit about text chunking, and we've got just a taste of text embeddings. So now we're going to take these three different topics, our high-level overview of the RAG process, text embeddings, and text chunking, and we're going to merge them all together and really understand the entire RAG pipeline.

So we're going to go through a complete RAG example and go through a lot of detail and really understand everything step-by-step. So let's get to it. Step number one, just as before, we're going to take some source document and chunk it into separate pieces of text.

<!-- diagram from video at 00:28 -->
```mermaid
flowchart LR
    B["Chunk source text"]
    D["#35;#35; Section 1: Medical Research<br/><br/>This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before.<br/><br/>#35;#35; Section 2: Software Engineering<br/><br/>This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    subgraph C["Chunks of Text"]
        C1["#35;#35; Section 1: Medical Research<br/><br/>This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before."]
        C2["#35;#35; Section 2: Software Engineering<br/><br/>This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
    D --> C1
    D --> C2
```

So for this example, I'm going to assume I just have two pieces of text here, just section one, medical research, and section two, software engineering. Step two, we're going to generate embeddings for each of these different chunks of text.

<!-- diagram from video at 00:42 -->
```mermaid
flowchart LR
    B["Chunk source text<br/>Generate embeddings"]
    subgraph C["Chunks of Text"]
        C1["#35;#35; Section 1: Medical Research<br/><br/>This year saw significant strides in our understanding of XDR-47, a “bug” we have not seen before."]
        C2["#35;#35; Section 2: Software Engineering<br/><br/>This division dedicated significant effort to studying various infection vectors in our distributed systems"]
    end
    C1 --> M["Imaginary Embedding Model"]
    C2 --> M
    M --> E1["[.97, 0.34]<br/>Very much about medicine and mentions ‘bug’"]
    M --> E2["[.30, .97]<br/>Very much about software, and ‘infection vectors’ kinda feels like medicine"]
    L1["How much the text talks about the medical field"] --> E1
    L2["How much the text talks about software eng."] --> E1
```

*(on screen: the red arrow of "How much the text talks about the medical field" points at the first number of the vector, and the arrow of "How much the text talks about software eng." at its second number)*

Now in this example, we're going to pretend that we have this imaginary, super-perfect embedding model. And this embedding model has two very important characteristics. First, we're going to assume that it always returns embeddings of length two, so just two separate numbers. And we're going to also assume that we know exactly what each number is really scoring about the source text.

Remember, in reality, that is not the case. But in this scenario, we're going to imagine we know exactly what each number is really talking about. So we're going to say that the first number is how much the text is talking about the medical field. And the second is how much the text is talking about software engineering.

So for the first chunk of text, when we embed it, this thing is definitely talking about medical research. So I would give it maybe a score of 0.97 to say, yes, absolutely, this is very much talking about the medical field. And then it also uses the term bug, which has a slight software engineering connotation. In addition, medical itself is pretty heavy on software engineering.

So I'm going to give it a score of 3.4 for software engineering. Then for the second piece of text here, well, it's definitely talking about software engineering. So I'm going to give it a score of 0.97 for that. And then it also mentions infection vectors, which has that connotation of medicine.

So I'll give it a slightly higher medicine score as well of 0.3. Now that we have generated these embeddings, we're going to go through an extra little step of mathematics here, something referred to as normalization.

<!-- diagram from video at 02:06 -->
```mermaid
flowchart LR
    B["Chunk source text<br/>Generate embeddings"]
    L1["How much the text talks about the medical field"] --> E1
    L2["How much the text talks about software eng."] --> E1
    E1["[0.97, 0.34]<br/>Very much about medicine and mentions ‘bug’"]
    E2["[0.30, 0.97]<br/>Very much about software, and ‘infection vectors’ kinda feels like medicine"]
    subgraph N["Normalization<br/>Scale magnitude of each pair to 1.0"]
        N1["[0.944, 0.331]"]
        N2["[0.295, 0.955]"]
    end
    E1 --> N1
    E2 --> N2
```

*(on screen: the red arrow of "How much the text talks about the medical field" points at the first number of the vector, and the arrow of "How much the text talks about software eng." at its second number)*

Now, you do not really have to understand normalization that much.

This is already going to be done for you in the vast majority of cases by the embedding API that you are using. This normalization step is going to scale the magnitude of each of these pairs of vectors to 1.0. And if you don't understand that terminology, totally fine. Don't sweat it too much.

Just understand that we're going to do a slight little adjustment to the actual magnitude of each number. Once we have generated these embeddings and normalized them, we can kind of visualize them on a plot like this.

<!-- diagram from video at 02:38 -->
*(on screen at 02:38: a plot with a circle around the origin; horizontal axis from "Not about medicine" to "About medicine", vertical axis from "Not about software" to "About software"; one arrow from the origin to each point on the circle, each arrow labelled "1.0")*

| Point | Coordinates |
| --- | --- |
| Software Engineering | (0.295, 0.955) |
| Medical Research | (0.944, 0.331) |

So on this plot, I've drawn a unit circle. And each of our points representing both those embeddings will lie exactly on the circle because we have normalized their lengths to exactly one.

So we've got the software engineering section up here. And here's medical research over here. So now that we have these embeddings, we're going to move on to the next step. In this step, we are going to take these embeddings and store them inside of something called a vector database.

<!-- diagram from video at 03:13 -->
```mermaid
flowchart LR
    B["Chunk source text<br/>Generate embeddings<br/>Store embeddings in vector database"]
    N1["[0.944, 0.331]<br/>‘Section 1: Medical Research...’"] --> V["Vector Database<br/>A database optimized for storing and comparing long lists of numbers - like embeddings"]
    N2["[0.295, 0.955]<br/>‘Section 2: Software Engineering...’"] --> V
```

This is a database that has been optimized for storing, comparing, and looking up long lists of numbers, exactly like what our embeddings are. Now, at this point in time, we kind of pause, we take a break, because this has all been pre-processing work that we did ahead of time. So at this point, we kind of just sit around and wait for a user to actually submit a query to our application. So we will imagine that at some point in time, finally, a user will come to our app and maybe type into a chatbot or something like that, either a question or their query.

Maybe in this case, their question is going to be something like, I'm curious about the company in particular. What did the software engineering department do this year?

<!-- diagram from video at 03:26 -->
```mermaid
flowchart LR
    B["Chunk source text<br/>Generate embeddings<br/>Store embeddings in vector database<br/>Embed user query, find closest embeddings"]
    Q["User’s Question<br/>I’m curious about the company. In particular, what did the software engineering dept do this year?"] --> M["Imaginary Embedding Model"]
    M --> E["[0.1, 0.89]<br/>‘Company’ kind of medicine related, but focused on software"]
    L1["How much the text talks about the medical field"] --> E
    L2["How much the text talks about software eng."] --> E
```

*(on screen: the red arrow of "How much the text talks about the medical field" points at the first number of the vector, and the arrow of "How much the text talks about software eng." at its second number)*

Now, at this point in time, we're going to take that user's question, and we're going to run it through the exact same imaginary embedding model. In this scenario, because the user's question is asking specifically about software engineering, I'll give it a score of 0.89.

And then because it's also talking about company, and again, software engineering is kind of tied up in the medical field, I'll give it a very slight medical score as well of 0.1. Now that we have this embedding, we're going to go and go through that normalization step again.

<!-- diagram from video at 04:11 -->
```mermaid
flowchart LR
    B["Chunk source text<br/>Generate embeddings<br/>Store embeddings in vector database<br/>Embed user query, find closest embeddings"]
    L1["How much the text talks about the medical field"] --> E
    L2["How much the text talks about software eng."] --> E
    E["[0.1, 0.89]<br/>‘Company’ kind of medicine related, but focused on software"]
    subgraph N["Normalization<br/>Scale magnitude of each pair to 1.0"]
        N1["[0.112, 0.993]"]
    end
    E --> N1
```

*(on screen: the red arrow of "How much the text talks about the medical field" points at the first number of the vector, and the arrow of "How much the text talks about software eng." at its second number)*

And then finally, we're going to make use of our vector database. We're going to take the user's query.

We're going to feed it into the vector database and say, please search through all the vectors we have stored inside of you and give us the vector that is closest in nature to this one.

<!-- diagram from video at 04:14 -->
```mermaid
flowchart LR
    B["Chunk source text<br/>Generate embeddings<br/>Store embeddings in vector database<br/>Embed user query, find closest embeddings"]
    U["[0.1, 0.89]<br/>User query"] -->|"Please give us the vector that is “closest” to this one"| V["Vector Database"]
    V --> R["[0.295, 0.955]<br/>‘Section 2: Software Engineering...’"]
```

So in our case, I would kind of expect to get back section two software engineering, because that's kind of what the user asked about over here. But let me tell you exactly what is happening inside of the vector database that is able to give us this very closely related result. Okay, so a little bit of math here.

Don't worry, it won't be too much. So when we take the user's query and add it onto this chart, we can see right away that visually, the user's query is just really close to software engineering.

<!-- diagram from video at 04:52 -->
*(on screen at 04:52: the same plot with a third arrow from the origin: the user query, right next to the Software Engineering point and far from Medical Research)*

| Point | Coordinates |
| --- | --- |
| User query | (0.112, 0.993) |
| Software Engineering | (0.295, 0.955) |
| Medical Research | (0.944, 0.331) |

So you and I as humans, we could look at this chart and say, oh, yeah, clearly these two things are very close. The user's query is very similar to software engineering.

So obviously, if we want to find some chunks inside the vector database related to the user query, this would be the one that we want. But of course, we are using computers here, and our computer doesn't actually just make a chart like this and then look at it. There's some actual calculation going on behind the scenes. So let's examine exactly what that calculation is.

And it's kind of important for you to know it because eventually when you start using vector databases, they're going to use a lot of terminology that's related to this kind of math going on behind the scenes. And to actually interface well with the vector database, you kind of need to have at least a very basic understanding of the math. So that's why I want you to understand it. All right, here's a high level look at the math that is being done inside of your vector database.

To find which embeddings are most similar to the user's query, we want to calculate something called the cosine similarity.

<!-- diagram from video at 05:52 -->
*(on screen at 05:52: on the left the plot enlarged, angle "a" between the User query and Software Engineering arrows, angle "b" between the User query and Medical Research arrows; on the right the slide "Cosine Similarity" with four bullets and two fractions, written here on one line each)*

- Cosine of the angle between the two vectors
- If they’re in the exact same direction we’d get 1.0
- If perpendicular, 0.0
- If completely opposite, -1.0

```text
cos(a) = A · B / (||A|| · ||B||) = (0.112, 0.993) · (0.295, 0.955) / (||(0.112, 0.993)|| · ||(0.295, 0.955)||) = 0.983
cos(b) = A · B / (||A|| · ||B||) = (0.112, 0.993) · (0.944, 0.331) / (||(0.112, 0.993)|| · ||(0.944, 0.331)||) = 0.398
```

This is the cosine of the angle between the user's query and each of the other embeddings stored in the database. So we'd want to find the angle A right here and take the cosine of it, and angle B right here and take the cosine of it. The math for this is shown on the right-hand side.

The result of this calculation will be a number between negative 1 and 1. If we get a result close to 1, as we did right here, then that means that we have found an embedding very similar to the user's query. Results closer to negative 1 mean we have found an embedding that are not at all similar to the user's query. In our case, the cosine similarity between our user query and the software engineering chunk is 0.983, meaning that these two embeddings are very similar.

So this is a sign to us that we would want to take the software engineering chunk of text and include it in our prompt with the user's question. Now, before we move on, one other quick thing that's going to be a little confusing right now, but it's going to be very, very helpful to know later on when you start working with vector databases. In a lot of vector database documentation, you're going to see something referred to as a cosine distance. This is different than the cosine similarity.

It is calculated as 1 minus the cosine similarity.

<!-- diagram from video at 07:07 -->
*(on screen at 07:07: the same slide, with a second heading "Cosine Distance" and four bullets added under the formulas)*

- Calculated as (1 - Similarity)
- Same direction, 0.0
- If perpendicular, 1.0
- If completely opposite, 2.0

This adjustment is often done just to give us an easier-to-interpret number. With a cosine distance, values close to 0 mean you have a large similarity, and larger values than that mean we have less similarity. Again, this is something you're going to see very often in vector database documentation, so just be aware of it whenever you see the term cosine distance and cosine similarity.

So now that we understand some of this math at a very high level, let's get back on track. Once we have found a text chunk with a high similarity to the user's question, we're going to take the user's question, add it into our prompt, and the text chunk that we found that's most relevant and put that into our prompt as well.

<!-- diagram from video at 07:37 -->
```mermaid
flowchart LR
    B["Chunk source text<br/>Generate embeddings<br/>Store embeddings in vector database<br/>Embed user query, find closest embeddings<br/>Add related chunks to the prompt"]
    Q["User’s Question<br/>How many bugs did engineers fix this year?"] --> P["Answer the user's question about the financial document.<br/><br/>#lt;user_question#gt;<br/>{user_question}<br/>#lt;/user_question#gt;<br/><br/>#lt;report#gt;<br/><br/>#lt;/report#gt;"]
    C["#35;#35; Section 2: Software Engineering<br/><br/>This division dedicated significant effort to studying various infection vectors in our distributed systems"] --> P
```

We then take that prompt and send it off to Claude. And that's the entire process in great, great detail.

### Lesson notes

Now that we've covered the basics of RAG, text chunking, and embeddings, let's walk through the complete RAG pipeline step by step. This detailed example will show you exactly how all the pieces fit together in a real implementation.

### Step 1: Chunk Your Source Text

First, we take our source document and break it into manageable chunks. For this example, we'll use two simple text sections:

- Section 1: Medical Research - "This year saw significant strides in our understanding of XDR-47, a 'bug' we have not seen before."
- Section 2: Software Engineering - "This division dedicated significant effort to studying various infection vectors in our distributed systems"

### Step 2: Generate Embeddings

Next, we convert each text chunk into numerical embeddings. To make this concept clear, let's imagine we have a perfect embedding model that always returns exactly two numbers, and we know what each number represents:

![Two text chunks pass through an imaginary embedding model, with arrows marking the medical and software engineering numbers.](images/7167baedf645.png)

In our imaginary model:

- First number: How much the text talks about the medical field
- Second number: How much the text talks about software engineering

So our medical research section gets an embedding of `[0.97, 0.34]` - very medical, somewhat software-related due to the word "bug". The software engineering section gets `[0.30, 0.97]` - very software-focused, but "infection vectors" has medical connotations.

### Normalization

Before storing these embeddings, they go through a normalization process that scales each vector to have a magnitude of 1.0. This is typically handled automatically by your embedding API, but it's important to understand that it happens.

![The medical and software embeddings scaled so each pair has magnitude 1.0, giving the normalized values below.](images/5694ebd1a8d7.png)

After normalization, our embeddings become `[0.944, 0.331]` and `[0.295, 0.955]`. We can visualize these on a unit circle where each point lies exactly on the circle's edge.

![Unit circle with medicine and software axes and arrows of length 1.0 to Medical Research and Software Engineering.](images/f08995bf43ba.png)

### Step 3: Store in Vector Database

The normalized embeddings get stored in a vector database - a specialized database optimized for storing, comparing, and searching through long lists of numbers like our embeddings.

![Medical Research embedding "0.944, 0.331" and Software Engineering embedding "0.295, 0.955" feed into a vector database.](images/c0f5e517c426.png)

At this point, we pause. All the work so far has been preprocessing that happens ahead of time. Now we wait for a user to submit a query.

### Step 4: Process User Query

When a user asks a question like "I'm curious about the company. In particular, what did the software engineering dept do this year?", we run their query through the same embedding model.

![The user question embedded by the imaginary embedding model as 0.1 for the medical field and 0.89 for software engineering.](images/e182b15de5aa.png)

This query gets embedded as `[0.1, 0.89]` - low medical score, high software engineering score. After normalization, it becomes `[0.112, 0.993]`.

### Step 5: Find Similar Embeddings

Now we ask the vector database: "Find the stored embedding that's closest to this user query embedding." The database returns the software engineering section because it's the most similar.

![User query vector "0.1, 0.89" goes to the vector database, which returns "0.295, 0.955" for the software engineering section.](images/02f8d982cfef.png)

### How Similarity Works: Cosine Similarity

The vector database uses cosine similarity to determine which embeddings are most similar. This measures the cosine of the angle between two vectors.

![Cosine similarity slide where the user query vector scores 0.983 with Software Engineering and 0.398 with Medical Research.](images/e9e58d87d381.png)

Key points about cosine similarity:

- Results range from -1 to 1
- Values close to 1 mean very similar
- Values close to 0 mean perpendicular (unrelated)
- Values close to -1 mean completely opposite

The calculation uses the dot product formula: `cos(a) = (A · B) / (||A|| · ||B||)`

![Cosine similarity slide where the user query vector scores 0.983 with Software Engineering and 0.398 with Medical Research.](images/1ead50fb7e5a.png)

In our example, the user query has a cosine similarity of 0.983 with the software engineering chunk and only 0.398 with the medical research chunk. The software engineering chunk is clearly the better match.

### Cosine Distance

You'll often see "cosine distance" in vector database documentation. This is simply `1 - cosine similarity`, which gives us an easier-to-interpret number where:

- Values close to 0 mean high similarity
- Larger values mean less similarity

### Step 6: Build the Final Prompt

Finally, we take the user's question and the most relevant text chunk we found, then combine them into a prompt for Claude:

![The question "How many bugs did engineers fix this year?" and the software engineering chunk feeding the prompt for Claude.](images/0a7e460e7f0b.png)

The prompt includes both the user's question and the relevant context from our document, allowing Claude to provide an informed answer based on the specific information in our knowledge base.

### The Complete Flow

That's the entire RAG pipeline from start to finish:

1. Chunk source documents
2. Generate embeddings for each chunk
3. Store embeddings in a vector database
4. When a user asks a question, embed their query
5. Find the most similar stored embeddings using cosine similarity
6. Add the relevant chunks to a prompt with the user's question
7. Send the enhanced prompt to Claude for a response

Understanding this process and the math behind it will help you work effectively with vector databases and debug issues when your RAG system isn't returning the results you expect.
