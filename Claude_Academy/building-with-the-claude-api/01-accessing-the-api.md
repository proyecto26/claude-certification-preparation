# Accessing the API

> Source: https://academy.claude.com/courses/building-with-the-claude-api/accessing-the-api · 3 min

### Video: Accessing the API

To help you understand how this works, I'm going to walk you through the full lifecycle of requests to the Anthropic API.

<!-- visual at 00:00 skipped: title card "Working with the API" on a dark background, on screen for the first 16 seconds -->

We are going to also take a brief look at what is going on behind the scenes inside of Claude. To get started with this walkthrough, we are going to consider a straightforward, standard chatbot app.

Let's imagine that you are building a web app and want to show a chat window to a user in the web browser. When the user enters a message and clicks send, their expectation is that some response will just magically appear.

<!-- diagram from video at 00:27 -->
*(on screen at 00:27: slide "Chat example", a chat window mock-up with an empty input field and a "Send" button; the "You" bubble is on screen alone first, then the "AI" bubble appears)*

| Chat window | |
| --- | --- |
| **You** | What is quantum computing? |
| **AI** | Quantum computing is a form of computing that uses quantum mechanical phenomena to perform operations on data in ways that can solve some problems much faster than classical computers. |

Now, like I said, I want to examine what is going on behind the scenes here to generate this text and display it on the screen. We are going to break this down into five separate steps, which I have outlined at the top of this diagram.

<!-- diagram from video at 00:39 -->
```mermaid
flowchart LR
    subgraph STEPS[" "]
        S1["Request to Server"] ~~~ S2["Request to<br/>Anthropic API"] ~~~ S3["Model Processing"] ~~~ S4["Response to Server"] ~~~ S5["Response to Client"]
    end
    subgraph APP["Web or Mobile App"]
        Y["You<br/>What is quantum computing?"]
        SEND["Send"]
    end
    subgraph SRV["Your Server"]
        SDK["Anthropic<br/>SDK"]
    end
    API["Anthropic<br/>API"]
    APP -->|"Request"| SRV
    SRV -->|"Request"| API
    API -->|"Response"| SRV
    SRV -->|"Response"| APP
```

And we're going to walk through each step one by one. When a user enters some text and clicks send, that text is going to be sent off to a server that you, the developer, implement.

<!-- diagram from video at 00:45 -->
```mermaid
flowchart LR
    subgraph APP["Web or Mobile App"]
        Y["You<br/>What is quantum computing?"]
        SEND["Send"]
    end
    SRV["Your Server"]
    APP -->|"Request"| SRV
    N1["Requests to Anthropic should not<br/>be made directly from client code"]
    N2["API requests requires a secret API<br/>key, which shouldn’t be exposed to<br/>the client"]
```

I mentioned this step just to make one thing clear. You should not attempt to access the Anthropic API directly from a web or mobile app.

Whenever you make a request to the API, you are required to include a secret API key. And the best way to make sure that this key stays secret is by never including it inside of your client-side app and only making requests to the API through a server that you implement. On to step two.

Once your server has received a request from the client, the server will make a request directly to the Anthropic API.

<!-- diagram from video at 01:15 -->
```mermaid
flowchart LR
    N1["Requests to the API can be<br/>made through a SDK or with a<br/>plain HTTP request"]
    N2["Input text is placed inside of a<br/>“user” message, which is then<br/>placed in a list of messages"]
    subgraph SRV["Your Server"]
        SDK["Anthropic<br/>SDK"]
    end
    API["Anthropic<br/>API"]
    SRV --> API
```

Usually, you'll make this request through one of the SDKs that Anthropic has published. There are official SDK implementations for Python, TypeScript, JavaScript, Go, and Ruby. Now, you don't have to use an SDK if you don't want to.

You can also make a plain HTTP request if you wish. When you make this request, you are required to pass along several pieces of data.

<!-- diagram from video at 01:40 -->
*(on screen at 01:40: the table drawn on the arrow from "Your Server" to "Anthropic API", on screen since 01:15)*

| Field | Purpose |
| --- | --- |
| API Key | Identifies your request to Anthropic |
| Model | Name of the model to use |
| Messages | List of “messages” containing the user’s input text |
| Max Tokens | Limit to how many “tokens” the model can generate |

In particular, you need to include an API key, the name of the model you wish to run, a list of messages, which will include the text that your user submitted, and a max tokens value, which limits the length of the text that Claude will generate. Next up is the Anthropic API, which is where our text will actually be generated.

This is where we are going to go into a little bit of detail on the text generation process within the language model. This process is complex, so I'm going to give you a simplified high-level overview. We are going to break down the text generation process into four separate stages.

<!-- diagram from video at 01:57 -->
```mermaid
flowchart LR
    REQ["Request"] --> API
    subgraph API["Anthropic API"]
        T["Tokenization"]
        E["Embedding"]
        C["Contextualization"]
        G["Generation"]
    end
    API --> RES["Response"]
    subgraph D[" "]
        UI["User input<br/>What is quantum computing?"]
        subgraph TK["Tokens"]
            T1["What"]
            T2["is"]
            T3["quantum"]
            T4["computing"]
            T5["?"]
        end
        UI --- TK
    end
    T --- D
```

In the first stage, the user's input will be broken down into smaller strings.

Each of these text chunks are referred to as a token. These tokens can be whole words, or a part of a word, or even a space or a symbol. To keep things clear, we are going to assume that each word forms one single token. Each token is then converted into an embedding.

<!-- diagram from video at 02:33 -->
```mermaid
flowchart TB
    subgraph API["Anthropic API"]
        T["Tokenization"]
        E["Embedding"]
        C["Contextualization"]
        G["Generation"]
    end
    subgraph TK["Tokens"]
        T1["What"]
        T2["is"]
        T3["quantum"]
        T4["computing"]
        T5["?"]
    end
    subgraph EM["Embeddings"]
        E1["-0.34<br/>0.87<br/>-0.92<br/>0.15<br/>0.59<br/>-0.61<br/>...<br/>-0.08"]
        E2["-0.11<br/>0.83<br/>-0.99<br/>0.37<br/>0.64<br/>-0.48<br/>...<br/>0.75"]
        E3["0.27<br/>-0.94<br/>0.42<br/>-0.16<br/>0.88<br/>0.09<br/>...<br/>0.55"]
        E4["-0.02<br/>0.77<br/>-0.63<br/>0.29<br/>0.54<br/>-0.98<br/>...<br/>0.85"]
        E5["0.35<br/>-0.86<br/>0.50<br/>-0.21<br/>0.97<br/>0.04<br/>...<br/>0.62"]
    end
    T1 --> E1
    T2 --> E2
    T3 --> E3
    T4 --> E4
    T5 --> E5
    E --- TK
    REQ["Request"] --> API
    API --> RES["Response"]
```

An embedding is a long list of numbers, and you can think of these lists as being like a number-based definition of a given word. Now, an interesting aspect of written language is that a single word can have many possible meanings, and it is only the word's position in a sentence and presence of other words around it that narrows the definition down to one particular meaning. For example, quantum is a word that has many different definitions, and when we see this word, we don't really know what it means until we see other words around it.

<!-- diagram from video at 02:42 -->
```mermaid
flowchart LR
    H["Possible meanings of “quantum”"]
    Q["quantum"]
    Q --> M1["A discrete, indivisible unit of a physical quantity, especially<br/>energy. From Latin #quot;quantus#quot; meaning #quot;how much.#quot;"]
    Q --> M2["Relating to quantum mechanics or quantum physics, a<br/>branch of physics dealing with atomic and subatomic<br/>particles."]
    Q --> M3["Extremely small or occurring at the subatomic level."]
    Q --> M4["Relating to quantum computing, which uses<br/>quantum-mechanical phenomena to perform operations on<br/>data."]
```

Likewise, each embedding can be thought of as containing all possible meanings of each word. To refine each embedding down to a single precise definition, a process known as contextualization is used.

<!-- diagram from video at 03:04 -->
```mermaid
flowchart TB
    subgraph API["Anthropic API"]
        T["Tokenization"]
        E["Embedding"]
        C["Contextualization"]
        G["Generation"]
    end
    subgraph EM["Embeddings"]
        E1["-0.34<br/>0.87<br/>-0.92<br/>0.15<br/>0.59<br/>-0.61<br/>...<br/>-0.08"]
        E2["-0.11<br/>0.83<br/>-0.99<br/>0.37<br/>0.64<br/>-0.48<br/>...<br/>0.75"]
        E3["0.27<br/>-0.94<br/>0.42<br/>-0.16<br/>0.88<br/>0.09<br/>...<br/>0.55"]
        E4["-0.02<br/>0.77<br/>-0.63<br/>0.29<br/>0.54<br/>-0.98<br/>...<br/>0.85"]
        E5["0.35<br/>-0.86<br/>0.50<br/>-0.21<br/>0.97<br/>0.04<br/>...<br/>0.62"]
    end
    E1 --- E2
    E1 --- E5
    E2 --- E4
    E2 --- E5
    E3 --- E4
    E4 --- E5
    C --- EM
    REQ["Request"] --> API
    API --> RES["Response"]
```

In contextualization, each embedding is adjusted based upon other embeddings around it. This process helps highlight the meaning of each embedding that makes the most sense given its neighbors.

The last step is generation, which is where the text actually gets written. By this point, each of the embeddings has absorbed a tremendous amount of information from their neighbors. The final processed embeddings are then passed to an output layer, which produces probabilities for each possible next word.

<!-- diagram from video at 03:26 -->
```mermaid
flowchart TB
    subgraph API["Anthropic API"]
        T["Tokenization"]
        E["Embedding"]
        C["Contextualization"]
        G["Generation"]
    end
    subgraph EM["Embeddings"]
        E1["-0.34<br/>0.87<br/>-0.92<br/>0.15<br/>0.59<br/>-0.61<br/>...<br/>-0.08"]
        E2["-0.11<br/>0.83<br/>-0.99<br/>0.37<br/>0.64<br/>-0.48<br/>...<br/>0.75"]
        E3["0.27<br/>-0.94<br/>0.42<br/>-0.16<br/>0.88<br/>0.09<br/>...<br/>0.55"]
        E4["-0.02<br/>0.77<br/>-0.63<br/>0.29<br/>0.54<br/>-0.98<br/>...<br/>0.85"]
        E5["0.35<br/>-0.86<br/>0.50<br/>-0.21<br/>0.97<br/>0.04<br/>...<br/>0.62"]
    end
    E5 --> OL["Output Layer"]
    OL --- P1["30%<br/>Quantum"]
    OL --- P2["23%<br/>Great"]
    OL --- P3["19%<br/>Are"]
    OL --- P4["10%<br/>What"]
    OL --- P5["10%<br/>This"]
    OL --- P6["8%<br/>To"]
    G --- EM
    REQ["Request"] --> API
    API --> RES["Response"]
```

Now, the model doesn't automatically pick the highest probability.

Instead, it uses a mix of probability and randomness to select words, which helps create more natural and varied responses. The selected word is then added on to the end of our list of embeddings, and the entire process repeats itself all over.

<!-- diagram from video at 03:53 -->
*(on screen at 03:53: the same Generation diagram one step later. A sixth column of numbers labelled "Quantum", with the same numbers as the fifth, is added to the right of the five embeddings, the arrow into "Output Layer" now starts at that column, and "Output Layer" shows six new boxes; "19% scientists" is bold, the other five are greyed)*

| Probability | Word |
| --- | --- |
| 30% | mechanics |
| 23% | information |
| 19% | **scientists** |
| 10% | data |
| 10% | supremacy |
| 8% | computers |

After generating each output token, the model will then pause and ask itself several questions to decide if it is done generating text.

<!-- diagram from video at 03:58 -->
```mermaid
flowchart TB
    subgraph API["Anthropic API"]
        T["Tokenization"]
        E["Embedding"]
        C["Contextualization"]
        G["Generation"]
    end
    subgraph OT["Output tokens"]
        O1["Quantum"]
        O2["mechanics"]
        O3["is"]
        O4["a"]
        O5["form"]
        O6["of"]
        O7["computing."]
        O8["EOS"]
    end
    Q1["Have we exceeded the<br/>“max tokens” provided<br/>with the request?"]
    Q2["Did we generate a<br/>token matching a<br/>stop sequence?"]
    Q3["Did we output an<br/>End of Sequence<br/>token?"]
    O8 --- Q3
    G --- OT
    REQ["Request"] --> API
    API --> RES["Response"]
```

First, it will count the number of tokens it has generated and see if it is larger than the max tokens parameter that was provided with the input request.

This max tokens parameter will limit the total number of tokens that the model will generate. There is also a special end-of-sequence token that the model can generate. This is not a regular word. It is a special signal that the model uses to indicate that it has reached what it considers to be a natural end to its generation and that it should stop.

Once the generation is complete, the API will send a response back to your server.

<!-- diagram from video at 04:32 -->
```mermaid
flowchart RL
    API["Anthropic<br/>API"]
    subgraph SRV["Your Server"]
        SDK["Anthropic<br/>SDK"]
    end
    API --> SRV
    N1["Output text placed into an<br/>“assistant” message"]
```

The response will contain a message, which has the generated text inside of it, along with usage and stop reason.

<!-- diagram from video at 04:36 -->
*(on screen at 04:36: the table drawn on the arrow from "Anthropic API" back to "Your Server", on screen since 04:32)*

| Data | Purpose |
| --- | --- |
| Message | Single “message” that contains the generated text |
| Usage | Number of input + output tokens |
| Stop Reason | Why the model stopped generation |

The usage is a count of the number of tokens that you fed into the model and the number of tokens that were generated. The stop reason will tell you exactly why the model decided to stop generating text, whether it hits a natural end-of-sequence token, or maybe it exceeded the allotted number of tokens.

Once your server has received this response, it will send the generated text back to your web or mobile app, where you will display it on the screen.

<!-- diagram from video at 04:58 -->
```mermaid
flowchart RL
    subgraph SRV["Your Server"]
        SDK["Anthropic<br/>SDK"]
    end
    subgraph APP["Web or Mobile App"]
        Y["You<br/>Define quantum computing"]
        AI["AI<br/>Quantum computing is a<br/>form of computing that<br/>uses quantum mechanical<br/>phenomena..."]
        SEND["Send"]
    end
    SRV -->|"Generated text"| APP
```

So that is the entire flow.

<!-- visual at 05:05 skipped: same illustration as the diagram at 00:39 (the full request and response flow with all five steps lit), shown again unchanged until the end -->

Now, we covered many topics in this video. I don't expect you to memorize any of this just yet.

The only goal is to start to get you familiar with some common terminology around accessing Claude through the API.

### Lesson notes

When building applications with Claude, understanding the complete request lifecycle helps you make better architectural decisions and debug issues more effectively. Let's walk through what happens from the moment a user clicks "send" in your chat interface to when Claude's response appears on screen.

![Chat window with a message from "You" reading "What is quantum computing?", a blank input box and a Send button.](images/2a8244ea430c.png)

### The Five-Step Request Flow

Every interaction with Claude follows a predictable pattern with five distinct phases: request to server, request to Anthropic API, model processing, response to server, and response to client.

![Step 1, Request to Server: a web or mobile app sends "What is quantum computing?" as a request to your server.](images/f2be1422feb4.png)

### Why You Need a Server

You should never make requests to the Anthropic API directly from client-side code. Here's why:

- API requests require a secret API key for authentication
- Exposing this key in client code creates a serious security vulnerability
- Anyone could extract the key and make unauthorized requests

Instead, your web or mobile app sends requests to your own server, which then communicates with the Anthropic API using the securely stored key.

### Making API Requests

When your server contacts the Anthropic API, you can use either an official SDK or make plain HTTP requests. Anthropic provides SDKs for Python, TypeScript, JavaScript, Go, and Ruby.

![Request to Anthropic API step: input text is placed inside a "user" message, which is then placed in a list of messages.](images/0493a78d946d.png)

Every request must include these essential fields:

- **API Key** - Identifies your request to Anthropic
- **Model** - Name of the model to use (like "claude-haiku-4-5")
- **Messages** - List containing the user's input text
- **Max Tokens** - Limit for how many tokens Claude can generate

### Inside Claude's Processing

Once Anthropic receives your request, Claude processes it through four main stages: tokenization, embedding, contextualization, and generation.

![Tokenization: the user input "What is quantum computing?" split into tokens "What", "is", "quantum", "computing" and "?".](images/704feacd29e6.png)

#### Tokenization

Claude first breaks your input text into smaller chunks called tokens. These can be whole words, parts of words, spaces, or symbols. For simplicity, think of each word as one token.

#### Embedding

Each token gets converted into an embedding - a long list of numbers that represents all possible meanings of that word. Think of embeddings as numerical definitions that capture semantic relationships.

![Diagram branching "quantum" to the four meanings listed below, plus its Latin root "quantus", meaning how much.](images/15f619b73e9b.png)

Words often have multiple meanings. For example, "quantum" could refer to:

- A discrete unit of physical quantity (physics)
- Quantum mechanics or quantum physics concepts
- Something extremely small or subatomic
- Quantum computing applications

#### Contextualization

Claude refines each embedding based on surrounding words to determine the most likely meaning in context. This process adjusts the numerical representations to highlight the appropriate definition.

![The Contextualization stage of the Anthropic API joined to five columns of decimals, such as -0.34 and 0.87, linked by arcs.](images/e2001111a3ce.png)

#### Generation

The contextualized embeddings pass through an output layer that calculates probabilities for each possible next word. Claude doesn't always pick the highest probability word - it uses a mix of probability and controlled randomness to create natural, varied responses.

![Next-word probabilities from the output layer: 30% "Quantum", 23% "Great", 19% "Are", 10% "What", 10% "This", 8% "To".](images/05f4f7ac6298.png)

After selecting each word, Claude adds it to the sequence and repeats the entire process for the next word.

### When Claude Stops Generating

After each token, Claude checks several conditions to decide whether to continue:

![Output tokens "Quantum mechanics is a form of computing." end in an end-of-sequence token, with the three stop checks below.](images/03c7c33b48f1.png)

- **Max tokens reached** - Has it hit the limit you specified?
- **Natural ending** - Did it generate an end-of-sequence token?
- **Stop sequence** - Did it encounter a predefined stop phrase?

### The API Response

When generation completes, the API sends back a structured response containing:

- **Message** - The generated text
- **Usage** - Count of input and output tokens
- **Stop Reason** - Why generation ended

![Response flowing from the Anthropic API back to the Anthropic SDK on your server, with output text in an "assistant" message.](images/e23c1a9b0b32.png)

Your server receives this response and forwards the generated text back to your client application, where it appears in the user interface.

![A chat app's question "What is quantum computing?" goes to your server's Anthropic SDK, then the Anthropic API, and back.](images/76fd18d82009.png)

### Key Takeaways

Understanding this flow helps you:

- Design secure architectures that protect your API keys
- Set appropriate token limits for your use case
- Handle different stop reasons in your application logic
- Debug issues by understanding where they might occur in the pipeline

Don't worry about memorizing every detail - the goal is familiarizing yourself with the terminology and overall process you'll encounter when working with Claude's API.
