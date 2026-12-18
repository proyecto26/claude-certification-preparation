# Flexible tool extraction

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/flexible-tool-extraction · 9 min

This lesson works with Claude Haiku 4.5, the model this course uses. Some newer models, including Claude Opus 5.5 and Claude Sonnet 5.5, return an error when you force a tool. See [Forcing tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#forcing-tool-use) for what to use instead.

### Video: Flexible tool extraction

Without a doubt, the number one downside to making use of tools for structured data extraction is having to write and manage these really big JSON schemas. So in this video, I'm going to show you a little trick to alleviate that pain. So here's what we're going to do. We are going to make one single schema with the name of something like toJSON, and then we will tell Claude that the inputs to it is going to be an object that has as many properties as Claude wants to add.

Then inside of our prompt, we will write out the actual structure that we want. So the actual listing of different properties that we expect and the different types. And then we will tell Claude to call this tool and pass in some argument that follows the structure that we listed out in our prompt. Now, yet again, this is another scenario where taking a look at an example is the easiest way to understand what's going on.

So let's go through a quick example. All right, so back over here, I want to again scroll up a little bit and find that section with tool schemas. Inside of here is the article detail schema, which we already used. And if you scroll down, you will find two JSON schema, which has all the same properties and description as what you just saw in that diagram a moment ago.

So we're going to make use of this schema as a flexible way of getting any kind of structure of data out of Claude. All right, so I will once again go down to the very bottom of the file and we're going to start in a brand new cell. I will then make my list of messages. Add a user message.

And to save time, as usual, I'm going to do a little bit of copy pasting from the cell above. So I'll go just right here and take that F string. Go back down. And put it right there.

I'm then going to update the prompt to tell Claude to call the to JSON tool. And then underneath article text, I'm going to be very clear with Claude and tell it exactly how to call that tool. So I'll say something to the effect of when you call to JSON, pass in the following structure. And then I will list out all the different properties that we need.

Now, notice we are in an F string here. So we need to use escape curly braces, which means we just need to double them up. And then I will list out the title. And I'll put in a little comment here.

So I'll say it should be a string. And this is going to be the title of the article. I'll copy that and replace it with author. And then topics will be a list of strings and say list of topics mentioned in the article.

Okay. So there is our user message. So now we are going to call Claude. We will get some flexible result just to distinguish from our earlier result variables we declared early inside of this file.

We'll call chat, pass in our messages, and then we do need to provide our list of tools. Don't forget about that. So we want to use our to JSON schema. And we want to force a tool use here.

So we'll pass in a tool choice. And we want to use the tool that is named to JSON. Alright, let's run this and see how we do. So I'll print out flexible results.

And now once again, there's our results. So we've got our input with a title, author, and then our list of topics. And so you can see right away that life is a lot easier when we are making use of this style of tool-based extraction. Because now if we need to change the structure of data coming out, all we have to do is make a very simple edit inside of this prompt.

So if I also want to get maybe the number topics, about just num topics. Let's make that an integer and say number of topics mentioned. And that's all we have to do. So I'd rerun that.

Once it's done, we can print out flexible results again. And now we should see number of topics listed as well. Alright, so again, this is a much more easy way of specifying the exact structure of the data that you want when you are making use of tool-based extraction. The one downside here is that your results in general are not going to be quite as good as writing out a dedicated schema.

But you're still going to get JSON, and it's still going to be high-quality JSON. Just at some extreme levels, you might notice that you're not getting quite as nice a structure as you might expect. So if you are writing a very critical data extraction task, you might want to go with the more hard-coded structure, which we saw back over here, where you specifically list out all the different properties you expect to see inside of a schema like this.

### Lesson notes

Writing detailed JSON schemas for structured data extraction can be a real pain point when working with AI tools. There's a clever workaround that lets you specify your desired data structure directly in your prompt instead of creating complex schemas.

### The Flexible Schema Approach

Instead of writing a detailed schema for every data extraction task, you can create one generic tool called `to_json` that accepts any object structure. The key is setting the input schema to allow additional properties, then specifying your exact requirements in the prompt itself.

![Tool spec for to_json whose input schema sets "json" to type "object" and "additionalProperties" to True, accepting any JSON.](images/ae6e50300afa.png)

This approach removes a major pain point - constantly writing and managing large JSON schemas. The results won't be quite as good as a dedicated schema, but you'll still get high-quality JSON output with much less setup work.

### How It Works

The process is straightforward:

- Create a single flexible schema that accepts any object structure
- In your prompt, specify exactly what data structure you want
- Tell Claude to call the `to_json` tool with your specified structure
- Use `tool_choice` to force Claude to use your tool

### Setting Up the Prompt

When writing your prompt, be very explicit about the structure you want. Here's an example of how to structure your request:

```
Analyze the article below and extract key data. Then call the to_json tool.

<article_text>
{result["text"]}
</article_text>

When you call to_json, pass in the following structure:
{{
    "title": str # title of the article,
    "author": str # author of the article,
    "topics": List[str] # List of topics mentioned in the article
}}
```



### Making the API Call

The API call uses the flexible schema and forces tool usage:

```python
flexible_result = chat(messages, tools=[to_json_schema], tool_choice="to_json")
```

### Easy Structure Changes

The real advantage becomes clear when you need to modify your data structure. Instead of rewriting an entire schema, you simply update your prompt. Want to add a field for the number of topics? Just add one line:

```python
"num_topics": int # Number of topics mentioned
```

That's it - no schema modifications needed.

### When to Use Each Approach

The flexible schema approach works great for:

- Rapid prototyping and experimentation
- Simple data extraction tasks
- Situations where you frequently change data requirements

Stick with dedicated schemas for:

- Critical production data extraction tasks
- Complex nested data structures
- When you need the highest possible accuracy

The flexible approach gives you about 90% of the quality with 10% of the setup work, making it perfect for most use cases where you need structured data extraction without the schema management overhead.
