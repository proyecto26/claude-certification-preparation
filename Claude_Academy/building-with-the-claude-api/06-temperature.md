# Temperature

> Source: https://academy.claude.com/courses/building-with-the-claude-api/temperature · 7 min

This lesson works with Claude Haiku 4.5 and with the `anthropic` package below version 1, both set up in "Making a request". Claude 4.7 and later models return an error for any temperature other than the default of 1.0, and later versions of the package have no `temperature` argument. On those models, guide the output with [your prompt](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices). The [effort parameter](https://platform.claude.com/docs/en/build-with-claude/effort) is a different control, for how much work Claude puts into a response.

### Video: Temperature

Earlier on inside this course, we spoke very briefly about how Claude actually generates text.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart LR
    subgraph IN["Inputs"]
        I1["What"]
        I2["do"]
        I3["you"]
        I4["think"]
    end
    G1["○ ○ ○"]
    G2["○ ○ ○"]
    G3["○ ○ ○"]
    G4["○ ○ ○"]
    H1["○ ○ ○ ○ ○ ○"]
    H2["○ ○ ○ ○ ○ ○"]
    subgraph SP["Selection probability"]
        P1["about 0.3"]
        P2["would 0.2"]
        P3["of 0.1"]
        P4["is 0.1"]
        P5["when 0.1"]
        P6["makes 0.05"]
        P7["we 0.05"]
    end
    NT["Next Token"]
    I1 --- G1
    I2 --- G2
    I3 --- G3
    I4 --- G4
    G1 --- H1
    G2 --- H1
    G3 --- H1
    G4 --- H1
    H1 --- H2
    H2 --- SP
    SP --- NT
```

*(on screen: a small neural network; each word is joined by a brace to three circles, many thin lines run from these twelve circles through two columns of six circles to seven circles, one beside each token on the right, and the box "Next Token" is still empty; the diagram above joins the groups of circles, not every circle; a small arrow points from the heading "Selection probability" down to the numbers)*

Remember, we feed some amount of text into Claude, like the words, what do you think? Claude is then going to tokenize this text, or break it up into smaller chunks. Claude is then going to go through a prediction phase, where it decides what possible words could come next, and assign a probability to each of those different options. Finally, in the sampling phase, a token is actually chosen based upon these probabilities. So in this diagram I have on the screen, given inputs of what do you think, possible next tokens might be about, would, of, and so on. Everything you see here on the right-hand side. Each of these gets assigned a probability. And then maybe in this case, Claude settles on about, as being the best possible next token.

<!-- diagram from video at 00:49 -->
*(on screen at 00:49: in the same diagram the dashed box "Next Token" now holds the word "about")*

So we would end up with the phrase, what do you think about? This entire process is then repeated to complete the sentence or complete the entire message.

Now, just to make sure things are really clear, the numbers I'm showing here are probabilities, the percentage chance of each token being selected. Now, just to make things a little bit more clear with these probabilities, I'm going to display them in a chart for the rest of this video.

<!-- diagram from video at 01:07 -->
*(on screen at 01:07: the list of tokens under "Selection probability", an arrow, and the same values as a bar chart with the axes "Selection probability" and "Token")*

| Token | Selection probability (list) | Bar in the chart |
| --- | --- | --- |
| about | 0.3 | 30% |
| would | 0.2 | 20% |
| of | 0.1 | 10% |
| is | 0.1 | 10% |
| when | 0.1 | 10% |
| makes | 0.05 | 5% |
| we | 0.05 | 5% |

So still the same probabilities, just in a format that's easier for us to understand. You also notice that I've kind of sorted them from left to right. There's no actual internal sorting going on.

I'm just sorting them, greatest to least probability, just to make this chart a little bit easier to understand. So now that we have a reminder on how Claude generates text, I want to show you one way that we can directly influence these probabilities and control which token Claude might actually decide to select. So we can control these probabilities using a parameter called temperature.

<!-- diagram from video at 01:41 -->
*(on screen at 01:41: slide "Temperature changes how likely each token is to be selected", two bar charts with the axes "Selection probability" and "Token")*

| Token | Low temperature (More deterministic output) | High temperature (More random output) |
| --- | --- | --- |
| about | 100% | 23% |
| would | 0% | 18% |
| of | 0% | 15% |
| is | 0% | 12% |
| when | 0% | 12% |
| makes | 0% | 11% |
| we | 0% | 9% |

Temperature is a decimal value between zero and one that we provide when we make our model call.

So whenever we call that converse function. Temperature is going to influence the exact distribution of probabilities. This is a little bit tricky to understand, so you can look at the plot or these charts I've got right here. Or alternatively, I put together a quick little demo with Claude itself, just to give you a better idea of what's going on.

So let me show you that demo. Okay, so this is the same chart we were just looking at in that diagram a moment ago.

<!-- diagram from video at 02:09 -->
*(on screen at 02:09: a demo page in the browser, "LLM Temperature Parameter Demo". A slider reads "Temperature: 0.49", between "0 (Deterministic)" and "1 (More Random)"; under it a bar chart "Selection Probability (%)" for the seven tokens, with "about" a little above 60 and the other six below 10; a tooltip on one bar reads "when", "Probability : 5.9%". The text box under the chart reads:)*

**How Temperature Works in LLMs:**

Temperature controls how deterministic or random the token selection is in language models:

- **Low Temperature (near 0):** Model becomes very deterministic, always picking the highest probability token.
- **High Temperature (near 1):** Model distributes probability more evenly across all possible tokens, introducing more randomness.

Whenever we provide a temperature value going down to zero, so you'll see I got temperature right here, the highest probability becomes more likely to occur.

So our highest probability was about, and it's going to increase all the way up to 100%.

<!-- diagram from video at 02:24 -->
*(on screen at 02:24: the slider is dragged to the left end and reads "Temperature: 0.00"; the bar "about" reaches 100 and the other six tokens have no bar)*

So at temperatures of zero, we start to get what we call deterministic output, where we always select the token that has the highest initial probability. Then, as we start to increase our temperature, it increases the chances of us selecting a token that has a lower initial probability.

So we go from maybe having a 0% chance of selecting we as the next best token, all the way up to, say, 9%.

<!-- diagram from video at 02:45 -->
*(on screen at 02:45: the slider is dragged to the right end and reads "Temperature: 1.00"; all seven tokens have a bar below 25, descending from "about" to "we"; the chart prints no percentages)*

So this is the theory behind temperature, but what does this actually mean in the real world? Well, we start to use different values of temperature, given the actual task that we're trying to complete. These are some example ranges and tasks that might fit into each sample range.

<!-- diagram from video at 02:57 -->
*(on screen at 02:57: slide "Temperature Ranges", three columns of four boxes; under them a double-headed arrow from "Less creative" on the left to "More creative" on the right)*

| Low Temp (0.0 - 0.3) | Medium Temp (0.4 - 0.7) | High Temp (0.8 - 1.0) |
| --- | --- | --- |
| Factual responses | Summarization | Brainstorming |
| Coding assistance | Educational content | Creative writing |
| Data extraction | Problem-solving | Marketing content |
| Content moderation | Creative writing with constraints | Joke generation |

For something like, say, data extraction, we really don't want a lot of randomness or creativity. If we give Claude a big chunk of text and ask it to extract very specific pieces of information, no real creativity required there whatsoever. We just want Claude to look at the exact text we provided and pull out the most relevant information.

And then on the higher temperature side, this is where we start to get more creative. We start to see less common tokens being used. We probably are going to want to use higher temperatures anytime we are doing any kind of really creative focused task, such as brainstorming, writing, maybe doing some really creative marketing, or something like a joke, where a lot of jokes really depend upon using words in ways that are not always quite expected.

Now that we understand what temperature is all about, let's go back over to our notebook and understand how we can adjust temperature on the fly. I would like to update our chat function so that it takes in a temperature argument that we're going to pass through to our create function call. So inside of the list of arguments, I'm going to add in temperature and I'm going to default my temperature to be 1.0. So I want to fall on the more creative side of things.

Then I'm going to take in that argument and add it into the params object as temperature. And that's all we have to do to add in support for adjusting the temperature inside of our application.

<!-- visual at 04:17 skipped: code illustration, same code as the page block "def chat(messages, system=None, temperature=1.0):" below -->

So now to test this out, I'm going to rerun this cell. I'm then going to go down to the next cell and I'm going to ask Claude to generate a one sentence movie idea.

And initially, I'm going to provide a temperature of 0.0.

<!-- diagram from video at 04:37 -->
*(on screen at 04:37: the next cell of `003_temperature.ipynb`)*

```python
messages = []

add_user_message(
    messages,
    "Generate a one sentence movie idea",
)
answer = chat(messages, temperature=0.0)

answer
```

So now in theory, I should be getting back movie ideas that always tend to be a little bit similar in nature. So I'm going to run this. And the first time I'm going to get back a time traveling archaeologist.

<!-- diagram from video at 04:46 -->
*(on screen at 04:46: output of the cell; the second run a few seconds later prints exactly the same sentence)*

```text
"A time-traveling archaeologist must prevent ancient artifacts from being stolen by a tech billionaire who's using them to build a doomsday device that harnesses their forgotten power."
```

You're going to see that this is a very common pattern, at least for me. I very often, when I have a temperature of 0, get movie ideas that are about a time traveling something. So if I run this again, I'm probably going to see another time traveling thing. Yep, same thing.

Maybe one more time. And yeah, same kind of idea. A jaded time traveling historian.

<!-- diagram from video at 05:05 -->
*(on screen at 05:05: output of the third run, still with `temperature=0.0`)*

```text
'A jaded time-traveling historian accidentally alters a pivotal moment in medieval history and must navigate court intrigue, avoid paradoxes, and find a way home while reluctantly mentoring the young peasant who will become an unexpected legend.'
```

Let's now try adjusting our temperature a little bit to hopefully encourage Claude to give us some more original or creative ideas.

I'm going to try adjusting my temperature up to 1.0. Now if I run this again, I hopefully will not get an idea about a jaded time traveler or something like that. And almost immediately, you can see that I do.

<!-- diagram from video at 05:24 -->
*(on screen at 05:24: the call in the cell is changed to the line below; output of the first run)*

```python
answer = chat(messages, temperature=1.0)
```

```text
'A jaded time-traveler falls in love with someone from Ancient Rome, but must decide whether to stay in the past or return to the future where a cure for their terminal illness awaits.'
```

So this is something to be aware of.

Just because you dial up the temperature doesn't mean you're always going to get dramatically different ideas. It just increases the chances of getting a different one. So if I run this again, I might end up seeing a more creative idea. Okay, that's definitely more creative.

<!-- diagram from video at 05:38 -->
*(on screen at 05:38: output of the second run with `temperature=1.0`)*

```text
"A burned-out detective must forge an unlikely alliance with the city's most notorious crime boss to rescue his kidnapped daughter before time runs out."
```

Nothing about time travel this time. And maybe one more test here. And there we go.

<!-- diagram from video at 05:44 -->
*(on screen at 05:44: output of the third run with `temperature=1.0`, on screen until the end of the video)*

```text
'A dejected but optimistic painter discovers her artwork comes to life at night, guiding her on a journey to reconnect with her estranged daughter through hidden messages in her paintings.'
```

Again, not about a time traveler or anything like that.

All right, so that is temperature. Now, remember, there's some general guidance here. Whenever we are doing tasks that require less creativity or whenever we want to have a very deterministic output, we want to use that lower temperature value. And whenever we have a task that requires a little bit more creativity, that's when we want to start to think about dialing up the temperature a little bit.

### Lesson notes

Temperature is a powerful parameter that controls how predictable or creative Claude's responses will be. Understanding how to use it effectively can dramatically improve your AI applications.

### How Claude Generates Text

Before diving into temperature, it helps to understand Claude's text generation process. When you send Claude a prompt like "What do you think?", it goes through three key steps:

- **Tokenization** - Breaking your input into smaller chunks
- **Prediction** - Calculating probabilities for possible next words
- **Sampling** - Choosing a token based on those probabilities

![Diagram of next token probabilities: "about" 0.3, "would" 0.2, "of", "is" and "when" 0.1 each, "makes" and "we" 0.05 each.](images/d88e34ddc8de.png)

In this example, Claude might assign a 30% probability to "about", 20% to "would", 10% to "of", and so on. The model then selects one token and repeats this entire process to build complete sentences.

![The token list turned into a bar chart: "about" 30%, "would" 20%, "of", "is" and "when" 10% each, "makes" and "we" 5%.](images/066db96fb6fb.png)

### What Temperature Does

Temperature is a decimal value between 0 and 1 that directly influences these selection probabilities. It's like adjusting the "creativity dial" on Claude's responses.

![At low temperature "about" is 100% and the rest 0%; at high temperature the seven tokens get 23, 18, 15, 12, 12, 11 and 9%.](images/1345e8473622.png)

At low temperatures (near 0), Claude becomes very deterministic - it almost always picks the highest probability token. At high temperatures (near 1), Claude distributes probability more evenly across options, leading to more varied and creative outputs.

### Interactive Temperature Demo

You can see temperature in action with Claude's interactive demo. Watch how the probability distribution changes as you adjust the temperature slider:

![Temperature demo slider at 0.49: "about" near 60 percent, "would", "of", "is", "when", "makes" and "we" under 10 percent.](images/ad9d8c12ce4f.png)

At temperature 0.0, "about" gets 100% probability - completely deterministic. At temperature 1.0, probabilities spread more evenly across all possible tokens, introducing randomness and creativity.

### Choosing the Right Temperature

Different tasks call for different temperature ranges:

![Low, medium and high temperature ranges and their uses, listed below, with an arrow from "Less creative" to "More creative".](images/a7a05b01e420.png)

#### Low Temperature (0.0 - 0.3)

- Factual responses
- Coding assistance
- Data extraction
- Content moderation

#### Medium Temperature (0.4 - 0.7)

- Summarization
- Educational content
- Problem-solving
- Creative writing with constraints

#### High Temperature (0.8 - 1.0)

- Brainstorming
- Creative writing
- Marketing content
- Joke generation

### Implementing Temperature in Code

Adding temperature support to your chat function is straightforward. Here's how to modify your existing function:

```python
def chat(messages, system=None, temperature=1.0):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature
    }
    
    if system:
        params["system"] = system
    
    message = client.messages.create(**params)
    return message.content[0].text
```

The key changes are adding `temperature=1.0` as a parameter and including `"temperature": temperature` in the params dictionary.

### Testing Temperature Effects

To see temperature in action, try generating movie ideas with different settings:

```python
# Low temperature - more predictable
answer = chat(messages, temperature=0.0)

# High temperature - more creative  
answer = chat(messages, temperature=1.0)
```

At temperature 0.0, you might consistently get responses like "A time-traveling archaeologist must prevent ancient artifacts from being stolen." At temperature 1.0, you'll see much more variety in themes, characters, and plot elements.

### Key Takeaways

Remember that temperature doesn't guarantee different outputs - it just changes the probability of getting them. Even at high temperatures, Claude might occasionally produce similar responses. The key is matching your temperature choice to your specific use case:

- Need consistent, factual responses? Use low temperature
- Want creative brainstorming? Dial up the temperature
- Somewhere in between? Medium temperatures work well for most general tasks

Temperature is one of the most practical parameters you can adjust to fine-tune Claude's behavior for your specific needs.
