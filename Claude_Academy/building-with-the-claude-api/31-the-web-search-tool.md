# The web search tool

> Source: https://academy.claude.com/courses/building-with-the-claude-api/the-web-search-tool · 7 min

**Important note:** Web search is enabled for your organization unless an administrator has disabled it in the [Claude Console](https://platform.claude.com/settings/capabilities).

### Video: The web search tool

There's another tool built directly into Claude named the Web Search Tool. As the name implies, this tool allows Claude to search the web for up-to-date or specialized information to answer a user's question. For example, if we ask about current events in quantum computing, Claude might decide to use this tool to find some up-to-date articles related to quantum computing and then use that content to formulate an answer.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "Web search tool", a sequence diagram with three lifelines; the reply from "Web" is a box "Search Results" with three result titles)*

```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    participant W as Web
    S->>C: What are the latest developments in quantum computing?
    C->>W: Search: quantum computing news
    W->>C: Search Results<br/>First Silicon-Based Quantum Computer<br/>Record Qubit Density Increase Report<br/>Big Tech in talks to invest in Q-Wave
    C->>S: Here are the latest developments in quantum computing:
```

Unlike the text editor tool, we do not have to provide an implementation to actually run the search.

The search is done entirely by Claude, and this makes this tool really easy to run and use. Let's write out some code to understand how this tool works. I'm back inside of a notebook. I've created a new one called 006WebSearch, and I've got a cell down here at the bottom with some typical code for running a request off to Claude.

<!-- diagram from video at 00:45 -->
*(on screen at 00:45: notebook `006_web_search.ipynb`; two collapsed cells, "# Load env variables and create client" and "# Helper functions", then this cell with an empty prompt)*

```python
messages = []
add_user_message(
    messages,
    """

    """,
)
response = chat(messages)
response
```

In the cell right above, I'm going to create a new variable called WebSearchSchema. This is going to be a schema that we author that we are going to include in our request off to Claude, and we're going to list it as a tool. This schema is going to enable the WebSearch functionality. So just like the text editor tool, we have to provide this very small schema that behind the scenes is going to get expanded into a much larger schema.

We're going to add in a couple of fields here in particular, a type with WebSearch_2025_0305, then a name of Web_Search, a max uses of five, and that's it for right now.

<!-- visual at 01:27 skipped: code illustration, same code as the first page block "web_search_schema = {" below (the one that ends with "max_uses": 5), typed into a new cell above the prompt cell -->

So now the max uses is the number of times that Claude can run a search. A single search can return multiple different search results, but depending upon the content in those search results, Claude might decide to do a follow-per search. This process can repeat several times.

So we are capping the number of times that Claude can search in total to just five. I'm going to go down here after running that cell, and I'm going to ask Claude, what's the best exercise for gaining leg muscle? And then I'm going to add in that schema that we just put together. So WebSearch_schema, like so.

<!-- diagram from video at 02:06 -->
*(on screen at 02:06: the prompt cell with the question and the schema passed in; the keyword is first typed as `tool=`, underlined in red, and is `tools=` when the cell is run)*

```python
messages = []
add_user_message(
    messages,
    """
    What's the best exercise for gaining leg muscle?
    """,
)
response = chat(messages, tools=[web_search_schema])
response
```

Now I'm going to run this and it's going to take a little bit of time to get a response back. The response we get back is going to be quite large. So I can scroll through it here and we're going to see that there is a, just a tremendous amount of information here.

<!-- diagram from video at 02:16 -->
*(on screen at 02:16: output of the cell, run in 43.8s, scrolled down fast and back to its top; almost all of it is long `encrypted_content` strings, which are not transcribed here ("…"); the beginning of the output reads as follows)*

```text
Message(id='msg_017UrXJhjv831SMmux9qz5pm', content=[TextBlock(citations=None, text="I'll help
you find information about the best exercises for gaining leg muscle. Let me search for some
current information on this topic.", type='text'),
ServerToolUseBlock(id='srvtoolu_01Bss5PiiGKzSFLqNFtoegSe', input={'query': 'best exercises for
gaining leg muscle mass strength'}, name='web_search', type='server_tool_use'),
WebSearchToolResultBlock(content=
[WebSearchResultBlock(encrypted_content='…
```

So to help you understand the response we got back, I want to show you a little part down version of this response.

Where I took this messages content list, and I removed a ton of content out of it, just so we can better understand what is going on. So here is a slightly redacted form.

<!-- diagram from video at 02:31 -->
*(on screen at 02:31: an unsaved editor tab "Untitled-1" with the shortened content list, lines 1 to 12; line 4 runs past the right edge of the editor and is cut off where "…" is written; a little later the "query" line is selected with the mouse)*

```python
[
    # Initial text block - Claude decides to use the web search tool
    TextBlock(
        text="I'll help you find information about the best exercises for building leg muscle. L…
    ),

    # Exact query Claude executed
    ServerToolUseBlock(
        input={
            "query": "best exercises building leg muscle strength scientific research"
        },
    ),
```

Again, this is the content list inside the response message. The content list is going to contain several different blocks, several blocks that we have not seen before.

Initially we get back a text block, which is kind of framing the entire response that Claude is giving us. Claude is saying that it's going to do a web search to better understand how to answer the question. Then we're going to see a server tool use block and inside there is the input to the search tool. We can see that's the exact query that Claude is going to use to search the web.

After that, we're going to see a listing of web search tool result block. And inside there are going to be many different web search result block. These are the different search results that Claude has received from that initial query.

<!-- diagram from video at 03:16 -->
*(on screen at 03:16: the same file, lines 14 to 30; the `WebSearchResultBlock(...)` on lines 17 to 21 is selected with the mouse; long lines are cut off by the right edge of the editor where "…" is written)*

```python
    # Search results that Claude found
    WebSearchToolResultBlock(
        content=[
            WebSearchResultBlock(
                title="Gluteus Maximus Activation during Common Strength and Hypertrophy Exercis…
                type="web_search_result",
                url="https://pmc.ncbi.nlm.nih.gov/articles/PMC7039033/",
            )
            # ...More search results...
        ],
    ),

    # Now Claude begin to answer the user's question
    TextBlock(
        text="\n\nBased on the search results, I'll provide information about the best exercises…
        type="text",
    ),
```

Now an actual query response will probably have many different search results in this case.

I removed all of them, but one just to better understand what's going on here. So this is an actual web search result. We can see the title of the page that Claude fetched and the actual URL. There's no content inside of here just yet.

This is just telling us exactly what Claude found when it did the search. Then Claude is going to begin by answering the user's question and it's going to answer the user's question with a variety of different text blocks that might include a citations list.

<!-- diagram from video at 03:46 -->
*(on screen at 03:46: the same file, lines 32 to 48; `citations`, then `CitationsWebSearchResultLocation` and the `url=` line are selected with the mouse; long lines are cut off by the right edge of the editor where "…" is written, and the value of `encrypted_index` is an encrypted string that is not transcribed)*

```python
    # Answering the user with a citation
    TextBlock(
        citations=[
            # Citation supports the statements that Claude is making
            CitationsWebSearchResultLocation(
                cited_text="Keywords: muscle growth, drop sets, supersets, accentuated eccentric…
                encrypted_index="…
                title="Maximizing Muscle Hypertrophy: A Systematic Review of Advanced Resistance…
                type="web_search_result_location",
                url="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6950543/",
            )
        ],
        text="Resistance training (RT) is one of the primary exercise interventions used to deve…
        type="text",
    ),
    TextBlock(
        text="\n\nThe most effective leg exercises typically involve:\n\n",
```

The citations list is text that is supposed to support the statements that Claude is making in some way. So in this case, Claude has cited some particular web page right here, and it is using this specific text to support the point or the argument that it's trying to make.

When we define the web search schema, there are a variety of different fields that we can add in. There's one field in particular that I really recommend you consider using if you ever have a good understanding of exactly what your users are going to be asking about. So in our case, we asked about the best leg exercises for gaining leg muscle. I don't know if you've ever searched online for exercise advice, but there are a tremendous number of blogs out there with probably just AI generated content.

And the advice that you get out of those blogs might not actually be the most accurate or give you the best idea of how to actually gain leg muscle. On the other hand, there are some websites that collect different publications such as PubMed.

<!-- visual at 04:38 skipped: live product, the PubMed home page (pubmed.ncbi.nlm.nih.gov) in a browser, with "NIH National Library of Medicine", a search box and the line "PubMed® comprises more than 38 million citations for biomedical literature from MEDLINE, life science journals, and online books."; later "nih.gov" is selected in the address bar -->

So this is a website maintained by the U.S. government. It contains a ton of different scholarly articles around medicine.

So we could search through here and find a tremendous amount of evidence-supported exercise advice. So it would be really fantastic if we could somehow tell Claude to only search this web page and content inside of it. That would allow us to make sure that we are giving the best possible advice to our users and not just some randomly generated stuff that we found online. In order to get Claude to only search this page, we're going to find the domain, which is nih.gov.

I'm then going to go back over to my notebook. I'm going to find my web search schema, and I'm going to add in an additional field here of allowed domains. I'm going to put in a list with nih.gov.

<!-- visual at 05:30 skipped: code illustration, same code as the second page block "web_search_schema = {" below (the one with "allowed_domains": ["nih.gov"]), edited in the schema cell -->

This is going to constrain Claude's search to only that domain right there, and it won't try to find anything else.

So now if I run this cell again and then make my request off to Claude again, I'm going to have to wait for the response to come back. But when we do get a response, we should be able to scroll through it a little bit and eventually see that we have a URL right here, and we should only have URLs belonging to the nih.gov domain.

<!-- diagram from video at 05:45 -->
*(on screen at 05:45: the new output, scrolled to a place between two long encrypted strings (not transcribed, "…"); "nih.gov" inside the URL is selected with the mouse)*

```text
…', page_age=None, title='Maximizing Muscle Hypertrophy: A
Systematic Review of Advanced Resistance Training Techniques and Methods - PMC',
type='web_search_result', url='https://pmc.ncbi.nlm.nih.gov/articles/PMC6950543/'),
WebSearchResultBlock(encrypted_content='…
```

We shouldn't see anything else. So again, this will allow us to make sure that we are giving at least some scientifically supported advice to our users.

Now, last thing I'm going to do is show you exactly how we are really intended to use this giant list of different types of blocks that we get back when we make use of this tool.

<!-- visual at 05:59 skipped: code illustration shown again, the "Untitled-1" file with the text block that has a `citations` list, already given at 03:46 -->

The thought process here is that you're going to render all the text blocks as plain text. And then whenever you get a web search result block or a citation web search result location, you might render those out inside the UI in such a way that makes it obvious to a user that you are trying to support your information in some way. Here's an example of how you might do that.

I wrote out a small page that is going to take all those different blocks we saw inside the response message and render them out.

<!-- diagram from video at 06:23 -->
*(on screen at 06:23: a web page in the browser, under a heading that ends with "Evidence-Based Guide"; first six cards in two columns, each with a page title and its domain, then sections with purple headings whose paragraphs end with a red link in square brackets; the page is scrolled down slowly, and a fourth section "Effective Training Approach" begins at the bottom)*

```text
Strength training for healthier bodies          Maximizing Muscle Hypertrophy
nia.nih.gov                                     ncbi.nlm.nih.gov

High vs Low Frequency Training                  Leg Power and Chronic Disease
pmc.ncbi.nlm.nih.gov                            pmc.ncbi.nlm.nih.gov

Four Types of Exercise                          Muscle Strength Gains in Women
nia.nih.gov                                     pmc.ncbi.nlm.nih.gov

Introduction
Resistance training (RT) is one of the primary exercise interventions used to develop strength and stimulate muscle hypertrophy. Increases in muscle mass are important components of conditioning in various sports due to the correlation between muscle cross-sectional area and muscle strength.[ncbi.nlm.nih.gov]

Compound Movements
Lower body exercises like squats, lunges, and deadlifts play an increasing role in developing hip extensor musculature. The primary muscles responsible for hip extension are gluteus maximus (GMax), long head of biceps femoris, semimembranosus, semitendinosus, and the ischiocondylar portion of the adductor magnus. The gluteus maximus has been identified as the primary muscle responsible for hip extension, especially in loaded exercises that involve simultaneous hip and knee extension, such as squats and leg press.[pmc.ncbi.nlm.nih.gov]

Exercises with Highest Muscle Activation
Research identifies several exercises that produce very high levels of muscle activation in the gluteus maximus: Exercises classified as producing very high levels of gluteus maximus activation (>60% of maximal voluntary isometric contraction) include: step-up, lateral step-up, diagonal step-up, cross over step-up, hex bar deadlift, rotational barbell hip thrust, traditional barbell hip thrust, American barbell hip thrust, belt squat, split squat, in-line lunge, traditional lunge, pull barbell hip thrust, modified single-leg squat, conventional deadlift, and band hip thrust. Among all these, the step-up exercise demonstrated the highest gluteus maximus activation.[pmc.ncbi.nlm.nih.gov]
```

At the very top right here, I've got a list of all my web search tool result blocks. So these are the different pages that Claude found when it did the web search. I'm then going to iterate through the entire list of blocks and show the text out of every single text block.

Whenever I found a text block that has a citation web search result location, I know that's a long term, so it's one of these right here.

<!-- visual at 06:53 skipped: code illustration shown again, the `CitationsWebSearchResultLocation(...)` lines of the "Untitled-1" file already given at 03:46 -->

Whenever I find one of those, I might render it with a little citation like so, where I'll show the domain, show the title of the page that I found, show the exact address of it, and then the exact cited text as well.

<!-- diagram from video at 07:12 -->
*(on screen at 07:12: the mouse is over the red link "[pmc.ncbi.nlm.nih.gov]" at the end of the "Compound Movements" paragraph and a small card pops up with the page title in bold, its address and the cited text in italics)*

```text
Gluteus Maximus Activation during Common Strength and Hypertrophy Exercises: A Systematic Review - PMC
https://pmc.ncbi.nlm.nih.gov/articles/PMC7039033/
Cited text: "Previous research has proposed an increasing role of hip extensor musculature with heavier lower body exercises (e.g., squats, lunges, and deadlifts) ..."
```

Again, this just allows our users to better understand how Claude is actually getting its information.

### Lesson notes

The notebooks for this course aren't available here.

Claude includes a built-in web search tool that lets it search the internet for current or specialized information to answer user questions. Unlike other tools where you need to provide the implementation, Claude handles the entire search process automatically - you just need to provide a simple schema to enable it.

![Our server asks about the latest quantum computing developments, then Claude searches the web and answers from three results.](images/f1edc5de25d4.png)

### Setting Up the Web Search Tool

To use the web search tool, you create a schema object. The `type` and `name` fields are required, and `max_uses` is optional:

```python
web_search_schema = {
    "type": "web_search_20250305",
    "name": "web_search", 
    "max_uses": 5
}
```

The `max_uses` field limits how many searches Claude can perform in a single turn. Claude might do follow-up searches based on initial results, so this prevents excessive API calls. A single search returns multiple results, but Claude may decide additional searches are needed.

### How the Response Works

When Claude uses the web search tool, the response contains several types of blocks:

- **Text blocks** - Claude's explanation of what it's doing
- **ServerToolUseBlock** - Shows the exact search query Claude used
- **WebSearchToolResultBlock** - Contains the search results
- **WebSearchResultBlock** - Individual search results with titles and URLs
- **Citation blocks** - Text that supports Claude's statements

![Response blocks with Claude's query "best exercises building leg muscle strength scientific research" and a nih.gov result.](images/a9c3f8db3229.png)

The response structure lets you see exactly what Claude searched for and which sources it found. Citations include the specific text Claude used to support its answers, along with the source URLs.

### Restricting Search Domains

You can limit searches to specific domains using the optional `allowed_domains` field. This is particularly useful when you want reliable, authoritative sources:

```python
web_search_schema = {
    "type": "web_search_20250305",
    "name": "web_search",
    "max_uses": 5,
    "allowed_domains": ["nih.gov"]
}
```

For example, when asking about medical or exercise advice, restricting to domains like PubMed (nih.gov) ensures you get evidence-based information rather than random blog content.

![PubMed home page with a search box and a note that it comprises more than 38 million citations for biomedical literature.](images/e9e7159ab9e9.png)

### Rendering Search Results

The different block types in the response are designed for specific UI rendering:

- Render text blocks as regular content
- Display web search results as a list of sources at the top
- Show citations inline with the text, including the source domain, page title, URL, and quoted text

![Six nih.gov source cards at the top, then an Introduction paragraph ending in an inline citation of ncbi.nlm.nih.gov.](images/cc9b802fe80e.png)

This structure helps users understand how Claude arrived at its answers and provides transparency about the sources being used. The citation format makes it clear which specific information came from which sources, building trust in the AI's responses.

### Practical Usage

The web search tool works best for:

- Current events and recent developments
- Specialized information not in Claude's training data
- Fact-checking and finding authoritative sources
- Research tasks requiring up-to-date information

Simply include the schema in your tools array when making API calls, and Claude will automatically decide when a web search would help answer the user's question.
