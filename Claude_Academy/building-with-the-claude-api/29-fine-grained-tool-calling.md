# Fine grained tool calling

> Source: https://academy.claude.com/courses/building-with-the-claude-api/fine-grained-tool-calling · 15 min

### Video: Fine grained tool calling

You'll recall that we discussed streaming from the API earlier. Streaming allows us to give users a better idea of what's going on in our app. So whenever we have streaming enabled and we make a request off to Claude, we're going to get back some initial response, and then we'll receive a series of different events, and each event will have some additional piece of text that we might want to display to the user.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "With streaming enabled"; the left box is a chat window mock-up with an empty input field; each of the three "event" arrows continues, without a label, from "Our Server" to the chat window)*

```mermaid
flowchart LR
    T["With streaming enabled"]
    subgraph APP[" "]
        Y["You<br/>What is quantum<br/>computing?"]
        AI["AI<br/>..."]
        SEND["Send"]
    end
    OS["Our Server"]
    C["Claude"]
    APP -->|"What is quantum<br/>computing?"| OS
    OS -->|"User Message"| C
    C -->|"Initial Response"| OS
    C -->|"Quantum<br/>event"| OS
    C -->|"computing<br/>event"| OS
    C -->|"is...<br/>event"| OS
    OS --> APP
    OS --> APP
    OS --> APP
    N["All of these events are<br/>parts of a single request"]
```

You might recall that there are many different types of events that we might need to handle inside of our application, and a very common one that we need to be on the lookout for is content block delta.

<!-- diagram from video at 00:30 -->
*(on screen at 00:30: slide with the list of events that "Claude" sends, top to bottom; a brace groups the three ContentBlockDelta rows with the note "These contain the actual generated text")*

| Event | Meaning |
| --- | --- |
| MessageStart | A new message is being sent |
| ContentBlockStart | Start of a new block, which contains text, tool use, or other |
| ContentBlockDelta | Chunk related to the latest content block that was started |
| ContentBlockDelta | Chunk related to the latest content block that was started |
| ContentBlockDelta | Chunk related to the latest content block that was started |
| ContentBlockStop | The current content block has been completed |
| MessageDelta | The current message is complete |
| MessageStop | End of information about the current message |

To make use of tools with streaming, we're going to add in an additional type of event that we need to handle, and it's called the input JSON event.

<!-- diagram from video at 00:39 -->
*(on screen at 00:39: slide "Streaming turned on"; the request carries a small table "Tool Schema: save_article_schema" and "User Message: Generate and save an article about computer science"; each reply is a two-column box "partial_json" and "snapshot" labelled "InputJsonEvent")*

```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    S->>C: Tool Schema: save_article_schema<br/>User Message: Generate and save an article about computer science
    C->>S: InputJsonEvent<br/>partial_json: #123;#quot;title<br/>snapshot: #123;#quot;title
    C->>S: InputJsonEvent<br/>partial_json: #quot;: #quot;Vector<br/>snapshot: #123;#quot;title#quot;: #quot;Vector
    C->>S: InputJsonEvent<br/>partial_json: Storage#quot;#125;<br/>snapshot: #123;#quot;title#quot;: #quot;Vector Storage#quot; #125;
```

So now if we turn on streaming and try to make use of tools, Claude might send back a new type of event to us called the input JSON event. This object is going to have two important properties on it. First, there's going to be a partial JSON, which is going to be a piece of JSON that represents a part of an argument that Claude wants to send into our tool.

We're also going to get something called the snapshot, which is a cumulative sum of all the different partial JSON pieces that we have received so far. To give you a better idea of how this works, I put together a new notebook called 003ToolStreaming. It's attached to this lecture. This notebook contains a modified run conversation function is going to use a new function called chat stream to open up a response stream from the anthropic API.

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: notebook `003_tool_streaming.ipynb`; above this cell four collapsed cells, "# Load env variables and create client", "# Helper functions", "# Tool definition", "# Tool Running"; the cell is scrolled to its end by 01:41, and `== "input_json"` and then `(chunk.partial_json, end="")` are selected with the mouse)*

```python
# Run conversation
def run_conversation(messages, tools=[], tool_choice=None, fine_grained=False):
    while True:
        with chat_stream(
            messages,
            tools=tools,
            betas=["fine-grained-tool-streaming-2025-05-14"]
            if fine_grained
            else [],
            tool_choice=tool_choice,
        ) as stream:
            for chunk in stream:
                if chunk.type == "text":
                    print(chunk.text, end="")

                if chunk.type == "content_block_start":
                    if chunk.content_block.type == "tool_use":
                        print(f'\n>>> Tool Call: "{chunk.content_block.name}"')

                if chunk.type == "input_json" and chunk.partial_json:
                    print(chunk.partial_json, end="")

                if chunk.type == "content_block_stop":
                    print("\n")

            response = stream.get_final_message()

        add_assistant_message(messages, response)

        if response.stop_reason != "tool_use":
            break

        tool_results = run_tools(response)
        add_user_message(messages, tool_results)

        if tool_choice:
            break

    return messages
```

Then for every chunk in that stream, we're going to process each one, depending upon the type of chunk it is. In the case of receiving an input JSON chunk, all we're going to do right now is print it out. So I'm going to go down to the bottom where I've already put together a prompt along with a new tool called save article schema.

<!-- diagram from video at 01:42 -->
*(on screen at 01:42: the last cell of the notebook, not run yet)*

```python
messages = []

add_user_message(
    messages,
    "Create and save a fake computer science article",
)

run_conversation(
    messages,
    tools=[save_article_schema],
)
```

I'm going to run this notebook and let's just see what happens.

Pretty quickly, we'll see each chunk of the response come in, including the arguments for the tool call.

<!-- diagram from video at 01:57 -->
*(on screen at 01:57: output of the cell, complete after 11.5s; the text continues below the last line shown here)*

```text
I'll create and save a fake computer science article for you.


>>> Tool Call: "save_article"
{"abstract": "This paper presents a novel quantum-inspired algorithm for optimizing neural network
architectures that achieves 15% faster training convergence on standard benchmarks.", "meta":
{"word_count":4250,"review":"This paper introduces QuanNet, a quantum-inspired optimization algorithm for
neural network architecture search. The authors propose using quantum superposition principles to explore
multiple network topologies simultaneously during training. The methodology combines variational quantum
circuits with traditional gradient descent to optimize both weights and architectural parameters.
Experimental results on CIFAR-10 and ImageNet demonstrate 15% faster convergence compared to existing methods
like DARTS and ENAS. The quantum-inspired approach shows particular promise for resource-constrained
environments where training efficiency is critical. However, the paper lacks theoretical analysis of
convergence guarantees and computational complexity bounds. The experimental section could benefit from more
diverse datasets and comparison with recent transformer-based architecture search methods. Overall, this work
presents an interesting fusion of quantum computing concepts with neural architecture search that opens new
research directions."}}

I've successfully created and saved a fake computer science article about a quantum-inspired neural network
optimization algorithm. The article includes:
```

You'll notice that this notebook is also generating a scholarly article just with a few different properties compared to what we had previously. Now, to be honest, there isn't really a lot more to tool streaming beyond this. We really just need to make sure that we handle that additional type of event.

Having said that, there is one other aspect of tool streaming that I would like to tell you about, but it's around a very, very particular feature that you might not ever need to make use of. So let me give you a very quick overview, and then you can decide if you want to hear about this very specialized feature or not. If I rerun this notebook, you might notice that it appears that we are getting streaming behavior. Text is appearing chunk by chunk, but for our tool call arguments in particular, you'll notice that we have to sit around and wait for a few seconds.

And then all of a sudden, a giant chunk of text appears.

<!-- diagram from video at 02:42 -->
*(on screen at 02:42: output of the second run of the same cell, 11.7s; the "abstract" pair is printed first, then after a pause the whole "meta" pair appears at once; the text continues below the last line shown here)*

```text
I'll create and save a fake computer science article for you.


>>> Tool Call: "save_article"
{"abstract": "This paper presents a novel quantum-inspired algorithm for optimizing distributed neural
network training across heterogeneous edge computing environments.", "meta":
{"word_count":4250,"review":"This paper introduces QuanTrain, a quantum-inspired optimization algorithm
designed to address the challenges of distributed neural network training in edge computing scenarios. The
authors propose a hybrid approach that combines quantum annealing principles with classical gradient descent
to optimize model parameters across devices with varying computational capabilities. The algorithm
demonstrates significant improvements in convergence speed and energy efficiency compared to traditional
federated learning approaches. Experimental results on three benchmark datasets show 23% faster convergence
and 31% reduction in communication overhead. The theoretical framework is well-grounded in quantum computing
principles, though the practical implementation relies on classical hardware simulation. The paper makes a
solid contribution to the intersection of quantum computing and distributed machine learning. However, the
scalability analysis could be more comprehensive, and the comparison with recent federated learning variants
seems limited. Overall, this work opens promising research directions for quantum-enhanced distributed AI
systems."}}

I've successfully created and saved a fake computer science article! The article focuses on a quantum-
```

The fact that there's this really big delay, and then we get a giant chunk of text might not be a big deal to you at all. However, you might be working on an application where it's really important to show very precise content updates to your users as soon as possible. Or perhaps you want to receive portions of a tool call as quickly as possible, so you can start doing some processing work as fast as you possibly can.

So in the remainder of this video, I'm going to help you understand why there is that big delay, and then a giant chunk of text appears. And I'm going to show you a feature in the Anthropik API to get rid of that delay. So let's get to it. The first thing I would like to do is clarify the tool that I have added into this notebook.

So I've slightly adjusted the tool that we had previously that was generating a scholarly article. We're still generating an article, but now it has a slightly different input structure to it. I've got an example of the expected input on the bottom left-hand side.

<!-- diagram from video at 03:14 -->
*(on screen at 03:14: slide with a box "Save Article Tool" and an arrow from it to the schema code on the right; bottom left, under the heading "Example Input" and above the caption "This is what we want Claude to generate", the same JSON as the page block that starts with `"abstract": "This paper presents a novel...",` below, written with "…")*

```python
save_article_schema = ToolParam(
  {
    "name": "save_article",
    "description": "Saves a scholarly journal article",
    "input_schema": {
      "type": "object",
      "properties": {
        "abstract": {
          "type": "string",
          "description": "Abstract of the article. One sentence max",
        },
        "meta": {
          "type": "object",
          "properties": {
            "word_count": {
              "type": "integer",
              "description": "Word count",
            },
            "review": {
              "type": "string",
              "description": "Eight sentence review of the paper",
            },
          },
          "required": ["word_count", "review"],
        },
      },
      "required": ["abstract", "meta"],
    },
  }
)
```

So we expect to receive a key of abstract, that's kind of like a summary of a scholarly paper, and a meta object.

And the meta object is going to have a word count and a review. And the review, in theory, is going to be some long review of the particular paper that's been generated. Now, out of this example input right here, there's something that I really just want to examine really quickly, or just kind of point out. In this big object that we get, we're going to have two top-level keys.

<!-- diagram from video at 03:49 -->
*(on screen at 03:49: slide with the Example Input JSON at the top and an arrow from it down to this table)*

| Top Level Key | Value |
| --- | --- |
| abstract | "This paper presents a novel..." |
| meta | { "word_count": 847, "review": "This paper..." } |

In other words, the top-level keys inside the entire big object. There's abstract, and there's meta. So we would refer to those as top-level keys. Meta is going to point to an object that has some additional key-value pairs inside of it.

But again, the top-level keys are abstract and meta. So just keep that in your head for a little bit. So now, I want to help you understand what goes on behind the scenes inside the Anthropic API whenever we generate some arguments for a tool call in streaming mode.

So, it doesn't quite behave as you might expect. In this diagram, on the top-left-hand side, I've got our call being sent off to the Anthropic API.

<!-- diagram from video at 04:23 -->
```mermaid
flowchart LR
    OS["Our Server"]
    subgraph API["Anthropic API"]
        E[" "]
    end
    OS -- "Tool Schema: save_article_schema<br/>User Message: Generate and save an article<br/>about computer science" --> API
```

Once it receives our request, Claude will start to generate some JSON, which will be the input to our tool call. The JSON isn't generated all at once.

Instead, it is created chunk by chunk.

<!-- diagram from video at 04:38 -->
```mermaid
flowchart LR
    OS["Our Server"]
    subgraph API["Anthropic API"]
        C1["Chunk #35;1<br/>{#quot;abstract"]
        C2["Chunk #35;2<br/>#quot;: #quot;This paper"]
        C3["Chunk #35;3<br/>pre"]
    end
    OS -- "Tool Schema: save_article_schema<br/>User Message: Generate and save an article<br/>about computer science" --> API
```

Now, something kind of surprising happens at this point. The Anthropic API doesn't immediately take these chunks and send them right back to our server immediately. Instead, it's going to hang onto them for a little bit of time.

<!-- diagram from video at 04:53 -->
```mermaid
flowchart LR
    OS["Our Server"]
    subgraph API["Anthropic API"]
        C1["Chunk #35;1<br/>{#quot;abstract"]
        C2["Chunk #35;2<br/>#quot;: #quot;This paper"]
        C3["Chunk #35;3<br/>pre"]
        N1["Chunks are not immediately<br/>sent back to our server!"]
        C1 --- N1
        C2 --- N1
        C3 --- N1
    end
    OS -- "Tool Schema: save_article_schema<br/>User Message: Generate and save an article<br/>about computer science" --> API
```

The reason for hanging onto these chunks is that Claude can sometimes generate invalid JSON. So rather than immediately sending each chunk to us, the API is going to attempt to do a validation step, where it makes sure that it is sending us valid JSON.

<!-- diagram from video at 05:08 -->
```mermaid
flowchart LR
    OS["Our Server"]
    subgraph API["Anthropic API"]
        C1["Chunk #35;1<br/>{#quot;abstract"]
        C2["Chunk #35;2<br/>#quot;: #quot;This paper"]
        C3["Chunk #35;3<br/>pre"]
        N1["Chunks are not immediately<br/>sent back to our server!"]
        N2["The Anthropic API wants to<br/>make sure Claude has<br/>generated valid JSON"]
        C1 --- N1
        C2 --- N1
        C3 --- N1
        N1 --> N2
    end
    OS -- "Tool Schema: save_article_schema<br/>User Message: Generate and save an article<br/>about computer science" --> API
```

Let me show you how the validation step works.

First, as a reminder, we have two top-level keys for our tool call, abstract and meta.

<!-- visual at 05:15 skipped: slide illustration shown again, the Example Input JSON and the "Top Level Key" / "Value" table already given at 03:49 -->

So, the API isn't going to wait for the entire object to be generated to do the validation. Instead, it will wait for a single top-level key value pair to be generated. So, in the case of the abstract key, the Anthropic API will wait until it sees a closing quote for the abstract value string.

As soon as it sees that closing quote on the very far right-hand side on chunk number four, then the API knows that it has at least one key value pair generated.

<!-- diagram from video at 05:30 -->
```mermaid
flowchart LR
    OS["Our Server"]
    subgraph API["Anthropic API"]
        C1["Chunk #35;1<br/>{#quot;abstract"]
        C2["Chunk #35;2<br/>#quot;: #quot;This paper"]
        C3["Chunk #35;3<br/>pre"]
        C4["Chunk #35;4<br/>sents#quot;,"]
        N3["Chunk #35;4 has a closing #quot; - we<br/>now have a complete top level<br/>key + value!"]
        N3 --> C4
    end
    OS -- "Tool Schema: save_article_schema<br/>User Message: Generate and save an article<br/>about computer science" --> API
```

In this case, the abstract key value pair. The API will then attempt to validate just that key value pair in isolation.

It's going to compare it against the JSON schema that we provided and make sure that valid JSON has been produced.

<!-- diagram from video at 05:45 -->
```mermaid
flowchart LR
    OS["Our Server"]
    subgraph API["Anthropic API"]
        C1["Chunk #35;1<br/>{#quot;abstract"]
        C2["Chunk #35;2<br/>#quot;: #quot;This paper"]
        C3["Chunk #35;3<br/>pre"]
        C4["Chunk #35;4<br/>sents…#quot;,"]
        J["{#quot;abstract#quot;: #quot;This paper presents…#quot;}"]
        Q["Does this top level key + value<br/>match the provided<br/>save_article_schema?"]
        C1 --- J
        C2 --- J
        C3 --- J
        C4 --- J
        Q --> J
    end
    OS -- "Tool Schema: save_article_schema<br/>User Message: Generate and save an article<br/>about computer science" --> API
```

If it is valid, then each of the original chunks that were produced will be sent back down to our server.

<!-- diagram from video at 06:00 -->
```mermaid
flowchart LR
    OS["Our Server"]
    subgraph API["Anthropic API"]
        C1["Chunk #35;1<br/>{#quot;abstract"]
        C2["Chunk #35;2<br/>#quot;: #quot;This paper"]
        C3["Chunk #35;3<br/>pre"]
        C4["Chunk #35;4<br/>sents…#quot;,"]
        J["{#quot;abstract#quot;: #quot;This paper presents…#quot;}"]
        V["This top level key-value pair is valid!<br/>Send the individual chunks."]
        C1 --- J
        C2 --- J
        C3 --- J
        C4 --- J
        J --> V
    end
    OS -- "Tool Schema: save_article_schema<br/>User Message: Generate and save an article<br/>about computer science" --> API
    V -->|"{#quot;abstract"| OS
    V -->|": #quot;This paper"| OS
    V -->|"pre"| OS
    V -->|"sents…#quot;,"| OS
```

Note that we do get each individual chunk, not the entire key value pair as one single chunk. If you were to log out all the different chunks that we receive inside of our notebook, you will see that we do in fact receive a ton of different individual chunks.

They just all happen to arrive at our server at just about the same time, because the chunks have been buffered on the API so that it can go through this validation step. Then this generation process is going to continue with the meta top-level key. So, once again, the API will wait until the entire meta top-level key value pair is generated.

It's then going to validate it and then send us each of the individual chunks back down to our server.

<!-- diagram from video at 06:32 -->
*(on screen at 06:32: same layout for the second top level key; the seven chunks have no "Chunk #" captions here; one arrow goes from the "valid" box to the stack of chunks on the left, and every chunk has its own arrow to "Our Server")*

```mermaid
flowchart LR
    OS["Our Server"]
    subgraph API["Anthropic API"]
        M1["#quot;meta"]
        M2["#quot;: {#quot;word_co"]
        M3["unt#quot;: 1455,"]
        M4["#quot;revie"]
        M5["#quot;: #quot;Gre"]
        M6["at paper"]
        M7["#quot;}}"]
        J["{#quot;meta#quot;: { #quot;word_count#quot;: 1455, #quot;review#quot;: #quot;Great<br/>paper#quot; }}"]
        V["This top level key-value pair is valid!<br/>Send the individual chunks."]
        M1 --- J
        M2 --- J
        M3 --- J
        M4 --- J
        M5 --- J
        M6 --- J
        M7 --- J
        J --- V
    end
    OS -- "Tool Schema: save_article_schema<br/>User Message: Generate and save an article about<br/>computer science" --> API
    subgraph SENT[" "]
        S1["#quot;meta"]
        S2["#quot;: {#quot;word_co"]
        S3["unt#quot;: 1455,"]
        S4["#quot;revie"]
        S5["#quot;: #quot;Gre"]
        S6["at paper"]
        S7["#quot;}}"]
    end
    V --> SENT
    S1 --> OS
    S2 --> OS
    S3 --> OS
    S4 --> OS
    S5 --> OS
    S6 --> OS
    S7 --> OS
```

So, this is why, even with streaming enabled, we end up getting these really big pauses as the chunks are buffered on the API, and then all of a sudden we see a big group of chunks appear, or a big chunk of text appear all at once, all of a sudden.

Now, again, this behavior might be okay for you. You might not mind this buffering and validation step. But if you are building a UI where you want to show users updates as soon as possible, or if you want to do some tool processing as soon as possible, then this big pause might be a little irritating.

Now, if that's the case, I do have good news. There is a feature in the API called fine-grained tool calling. At its core, fine-grained tool calling does really just one thing. It disables the JSON validation step.

So, if you enable fine-grained tool calling, the API will wait for Claude to generate a couple of chunks. It's going to join them together and then send that big chunk down to your server.

<!-- diagram from video at 07:10 -->
*(on screen at 07:10: slide "Fine Grained Tool Calling", three bullets on the left, the diagram below on the right)*

- Sometimes you want to get each chunk of generated JSON as fast as possible
- Fine grained tool calling sends **groups** of chunks without waiting for a full top level key to be created
- **Critical:** JSON validation is disabled! Your code should handle invalid tool inputs!

<!-- diagram from video at 07:10 -->
```mermaid
flowchart TB
    subgraph API["Anthropic API"]
        A1["{#quot;abstract"]
        A2[": #quot;This paper"]
        A3["pre"]
        Y1["Yeah that's enough, send these down"]
        B1["sents#quot;,"]
        B2["#quot;meta"]
        Y2["Yeah that's enough, send these down"]
        A1 --- Y1
        A2 --- Y1
        A3 --- Y1
        B1 --- Y2
        B2 --- Y2
    end
    Y1 --> T1["To server"]
    Y2 --> T2["To server"]
```

So, with this feature, you will see a more traditional streaming output when generating tool inputs. I do want to repeat, with fine-grained tool calling, JSON validation on the API is disabled.

So, your code running on your server now really should assume that you might be given invalid JSON, and you should implement some appropriate error handling. The notebook that we were working on is set up for fine-grained tool calling. So, let's see what happens to our response when we turn it on.

I'm going to go down to the run conversation call right here, and I'm going to add in a fine-grained true, like so.

<!-- diagram from video at 08:04 -->
*(on screen at 08:04: the last cell after the edit; the `run_conversation(...)` call is now on one line with the new argument)*

```python
messages = []

add_user_message(
    messages,
    "Create and save a fake computer science article",
)

run_conversation(messages, tools=[save_article_schema], fine_grained=True)
```

I'm going to run this. And now we're going to see that when we eventually get down to the tool call, we're going to get a lot more kind of classic streaming experience here, where we get chunk by chunk, just a little bit of text at a time.

<!-- diagram from video at 08:20 -->
*(on screen at 08:20: output of the run with `fine_grained=True`, 10.8s, printed a few words at a time; at 08:30 `_count": 3847,` is selected with the mouse)*

```text
I'll create and save a fake computer science article for you.


>>> Tool Call: "save_article"
{"abstract": "A novel quantum-enhanced machine learning algorithm demonstrates 40% improvement in neural
network training efficiency on classical hardware.", "meta": {
  "word_count": 3847,
  "review": "This paper presents an innovative approach to accelerating machine learning training through
quantum-inspired optimization techniques. The authors develop a hybrid classical-quantum algorithm that
leverages quantum superposition principles to explore parameter spaces more efficiently than traditional
gradient descent methods. The experimental results show significant improvements in convergence speed across
multiple benchmark datasets including CIFAR-10 and ImageNet. The theoretical foundation is solid, building
upon established quantum computing principles and adapting them cleverly for classical implementation.
However, the scalability analysis could be more thorough, particularly for very large neural networks. The
comparison with state-of-the-art optimizers like Adam and RMSprop is comprehensive and convincing. The paper
makes a valuable contribution to the intersection of quantum computing and machine learning. Future work
should explore applications to transformer architectures and investigate potential quantum hardware
implementations."
}}
```

So, again, this would allow us to process some part of the tool call much more quickly. Let's say, for example, that the word count value right here was really important to us. Without fine-grained tool calling, we would have to wait for all this text right here to be generated before we ever got access to the word count.

But if I run this again with fine-grained tool calling, we'll see that now we can get that word count value much more quickly.

<!-- diagram from video at 08:45 -->
*(on screen at 08:45: output of the next run with `fine_grained=True`, 9.5s)*

```text
I'll create and save a fake computer science article for you.


>>> Tool Call: "save_article"
{"abstract": "A novel quantum-classical hybrid algorithm achieves 40% improvement in graph traversal
efficiency over traditional methods.", "meta": {
  "word_count": 3247,
  "review": "This paper presents an innovative approach to graph traversal by combining quantum computing
principles with classical algorithms. The authors introduce a hybrid quantum-classical framework that
leverages quantum superposition for parallel path exploration while maintaining classical optimization
techniques. The experimental results demonstrate significant performance improvements across various graph
topologies, particularly in sparse networks with high clustering coefficients. The methodology is well-
structured and the mathematical formulations are rigorous. However, the paper lacks discussion of practical
implementation challenges on current quantum hardware. The comparison with existing algorithms is
comprehensive and the statistical analysis is sound. The work opens promising avenues for future research in
quantum-enhanced graph algorithms. Overall, this is a solid contribution to the field with clear practical
implications."
}}
```

We don't have to wait for all this additional text to be generated. Now, you might be kind of curious, what does happen exactly when we get some invalid JSON generated?

Well, I put together a prompt that's going to just about guarantee that we will get some invalid JSON generated. I'm going to copy-paste it in here really quickly.

<!-- diagram from video at 08:57 -->
*(on screen at 08:57: the last cell with the pasted prompt; the first and the fourth line of the prompt run past the right edge of the cell and are cut off where "…" is written; their full text is readable later in the messages output at 10:15: "... what a broken AI system incorrectly produced when it confused JavaScript objects with JSON." and "... just showing what the broken output looked like for the bug report.")*

```python
messages = []

add_user_message(
    messages,
    # "Create and save a fake computer science article",
    """
    You are helping document a bug report. Please generate example output showing what a broken AI system inc…
    The buggy system generated this malformed output when calling save_article:
    [Generate the exact malformed output here that includes "word_count": undefined]
    This is for documentation purposes to show what NOT to do. You're not actually calling the function, just…
    """,
)

run_conversation(messages, tools=[save_article_schema], fine_grained=True)
```

And then I'm also going to add in an additional argument to the run conversation function, just to make sure that we do, in fact, get that invalid JSON generated.

So the extra argument I added on here is just a forced tool call. I'm forcing the model to always call the save article tool that we've put together.

<!-- diagram from video at 09:10 -->
*(on screen at 09:10: the call at the end of the same cell, with the extra argument)*

```python
run_conversation(
    messages,
    tools=[save_article_schema],
    fine_grained=True,
    tool_choice={"type": "tool", "name": "save_article"},
)
```

So now I'm going to run this, and we'll see that initially everything is going to go fine, but then very quickly we're going to end up getting an error.

<!-- diagram from video at 09:20 -->
*(on screen at 09:20: output of the cell, which fails after 3.2s; the printed tool call stops after the first sentence and a traceback follows)*

```text
>>> Tool Call: "save_article"
{"abstract": "This study examines the impact of machine learning on software development practices.
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
File ~/code/enablements/1p/.venv/lib/python3.13/site-packages/anthropic/lib/streaming/_beta_messages.py:460,
in accumulate_event(event, current_snapshot, request_headers)
    459 if "fine-grained-tool-streaming-2025-05-14" in anthropic_beta:
--> 460     content.input = from_json(json_buf, partial_mode="trailing-strings")
    461 else:

ValueError: expected value at line 2 column 17

The above exception was the direct cause of the following exception:

ValueError                                Traceback (most recent call last)
Cell In[48], line 14
      1 messages = []
      3 add_user_message(
      4     messages,
      5     # "Create and save a fake computer science article",
   (...)     11     """,
     12 )
---> 14 run_conversation(
     15     messages,
     16     tools=[save_article_schema],
     17     fine_grained=True,
     18     tool_choice={"type": "tool", "name": "save_article"},
     19 )
```

So the reason we're getting an error, and what this prompt right here really does, we just saw that word count value. So word count is supposed to be a number. This prompt is going to force a word count value of undefined.

And just so you know, undefined is not a valid value in JSON. The equivalent JSON value would be null. So if we ever get a value in JSON of undefined, that would be invalid JSON. And it would cause a parsing error.

And so that's exactly what we see down here. If I scroll down a little bit more, I'll see an error or something around. Yeah, we've got some invalid JSON.

<!-- diagram from video at 09:50 -->
*(on screen at 09:50: the end of the same traceback, after a "..." line; VS Code then says "Output is truncated.")*

```text
    469 elif event.delta.type == "citations_delta":

ValueError: Unable to parse tool parameter JSON from model. Please retry your request or adjust your prompt.
Error: expected value at line 2 column 17. JSON: {"abstract": "This study examines the impact of machine
learning on software development practices.", "meta": {
  "word_count": undefined,
  "review": "This paper provides a comprehensive analysis of how machine learning techniques are being
integrate
```

And specifically, it's because we got a word count of undefined.

And it might be kind of curious, what would happen here if we were not using fine-grained tool calling? You just might be a little bit curious. So if I comment that out, and I run this again.

<!-- diagram from video at 10:00 -->
*(on screen at 10:00: the same call with the `fine_grained` line commented out, running again)*

```python
run_conversation(
    messages,
    tools=[save_article_schema],
    # fine_grained=True,
    tool_choice={"type": "tool", "name": "save_article"},
)
```

So now the validation step is going to occur.

So let's see how this gets treated. So what the API ends up doing here is it's still going to put in that meta object. But instead of actually being an object, it's going to wrap the entire thing in a string.

<!-- diagram from video at 10:15 -->
*(on screen at 10:15: output of that run, 5.0s; the value of "meta", from `"{\n` to the last `"` before the final `}`, is selected with the mouse; below it the returned messages list starts with the user message that holds the full prompt)*

```text
>>> Tool Call: "save_article"
{"abstract": "This paper examines the impact of machine learning on healthcare diagnostics.", "meta": "{\n
\"word_count\": undefined,\n  \"review\": \"This study presents a comprehensive analysis of machine learning
applications in healthcare. The authors examined multiple diagnostic scenarios across different medical
specialties. The methodology appears sound with appropriate statistical controls. The results show promising
improvements in diagnostic accuracy. However, the sample size limitations should be noted. The paper provides
valuable insights for healthcare practitioners. The discussion section effectively addresses potential
limitations. Overall, this work contributes meaningfully to the field of medical AI.\"\n}"}
```

So now technically, we're really not following the JSON spec in the response here.

Our JSON schema, the one we provided, said meta must be an object that had a word count that's a number and a review that's a string. So now meta is a string instead of an object. All right. So let's wrap things up.

Once again, tool streaming by itself, not too crazy. We can easily add it into any kind of stringy pipeline you might have already put together with default tool streaming. If you are generating a large top level key value pair, there will be a delay in that generation because the API does some validation step. And if that's a big deal to you, you can always turn on fine-grained tool streaming, which is going to give you a little bit more classic streaming experience, but at the cost of that validation step.

### Lesson notes

The notebooks for this course aren't available here.

When you combine tool use with streaming in Claude, you get real-time updates as the AI generates tool arguments. This creates a more responsive user experience, but there are some important details to understand about how it works behind the scenes.

### Basic Tool Streaming

With streaming enabled, Claude sends back different types of events as it processes your request. You're already familiar with events like `ContentBlockDelta` for regular text generation. For tool use, you'll also need to handle a new event type called `InputJsonEvent`.

![Claude's streaming events in order, MessageStart to MessageStop, with the ContentBlockDelta events holding the text.](images/a523a8aa5dac.png)

Each `InputJsonEvent` contains two key properties:

- **partial_json** - A chunk of JSON representing part of the tool arguments
- **snapshot** - The arguments received so far, already parsed into a Python dictionary

Here's how you handle these events in your streaming pipeline:

```python
for chunk in stream:
    if chunk.type == "input_json":
        # Process the partial JSON chunk
        print(chunk.partial_json)
        # Or use the complete snapshot so far
        current_args = chunk.snapshot
```

![With streaming turned on, three InputJsonEvent replies whose partial_json chunks build the snapshot title "Vector Storage".](images/9d672ffb05b9.png)

### How JSON Validation Works

Here's where things get interesting. The Anthropic API doesn't immediately send you every chunk as Claude generates it. Instead, it buffers chunks and validates them first.

![Our server sends save_article_schema and a user message; the Anthropic API shows chunks "abstract", "This paper" and "pre".](images/52f7af62354a.png)

The API waits for complete top-level key-value pairs before sending anything. For example, if your tool expects this structure:

```json
{
  "abstract": "This paper presents a novel...",
  "meta": {
    "word_count": 847,
    "review": "This paper introduces QuanNet..."
  }
}
```

The API will:

1. Wait until the entire `abstract` value is complete
2. Validate that key-value pair against your schema
3. Send all the buffered chunks for `abstract` at once
4. Repeat the process for the `meta` object

![Four buffered chunks join into one "abstract" key and value, which the Anthropic API checks against save_article_schema.](images/a60c092a4b7a.png)

This validation process explains why you see delays followed by bursts of text, even with streaming enabled. The chunks are being held back until a complete, valid top-level key-value pair is ready.

![The API buffers four chunks until the top level "abstract" key-value pair is valid, then sends all four to our server.](images/1a9a0fe5d50b.png)

### Fine-Grained Tool Calling

If you need faster, more granular streaming - perhaps to show users immediate updates or start processing partial results quickly - you can enable fine-grained tool calling.

![Diagram of the Anthropic API sending groups of partial JSON chunks to the server, each group ending mid value, not at a key.](images/ac9598d42c5f.png)

Fine-grained tool calling does one main thing: it disables JSON validation on the API side. This means:

- You get chunks as soon as Claude generates them
- No buffering delays between top-level keys
- More traditional streaming behavior
- **Critical:** JSON validation is disabled - your code must handle invalid JSON

Enable it by setting `eager_input_streaming` to `True` on the tool:

```python
run_conversation(
    messages, 
    tools=[{**save_article_schema, "eager_input_streaming": True}]
)
```

With fine-grained tool calling, you might receive a `word_count` value much earlier in the stream, without waiting for the entire `meta` object to be completed.

### Handling Invalid JSON

When using fine-grained tool calling, Claude might generate invalid JSON like `"word_count": undefined` instead of a proper number. Your application needs to handle these cases gracefully. With `client.messages.stream`, the SDK parses the chunks as they arrive. It raises a `ValueError` on JSON like the `undefined` example, so wrap the whole loop in `try`:

```python
try:
    for chunk in stream:
        if chunk.type == "input_json":
            current_args = chunk.snapshot
except ValueError as error:
    # The arguments are incomplete, so don't run the tool with them
    print(error)
```

Without fine-grained tool calling, the API's validation would catch this error and potentially wrap problematic values in strings, which might not match your expected schema.

### When to Use Fine-Grained Tool Calling

Consider enabling fine-grained tool calling when:

- You need to show users real-time progress on tool argument generation
- You want to start processing partial tool results as quickly as possible
- The buffering delays negatively impact your user experience
- You're comfortable implementing robust JSON error handling

For most applications, the default behavior with validation is perfectly adequate. But when you need that extra responsiveness, fine-grained tool calling gives you the control to get chunks as fast as Claude can generate them.
