# Accessing the API

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/accessing-the-api · 1 min

### Video: Accessing the API

To get started, I want to walk you through a small example app, a straightforward, standard chatbot application. So let's imagine that you are making a web app and you want to show a chat interface to a user where a user can enter in some message and then click on send. Whenever they do so, their expectation is that some response is going to just magically appear.

But let's examine what's going on behind the scenes to actually make this happen. Whenever a user submits some text, a request containing that text is going to be made to your server. Your server is then going to use the Bedrock client to make a request to the AWS Bedrock service, where the Anthropik models are actually hosted. And this request made to the Bedrock service will include something called a user message, which contains the text the user submitted, and a model ID, which specifies which model we want to run.

The chosen model is going to run, it's going to generate some text, and it's going to be sent back to your server inside of something called an assistant message. Your server can then take that generated text and send it back down to the browser, where it can be rendered on the screen for the user to view. Now, in this section of the course, we're going to be entirely focused on this communication layer between this Bedrock client and the Bedrock service. We're going to investigate how to make API requests, how to access generated text, and discover some common design patterns along the way.

Before we move on, I want to clarify a common point of confusion, specifically the difference between the Bedrock API and the Anthropik API. First, a very quick review. Earlier on inside this course, we discussed the Quad Sonnet and the Quad Haiku models. These models are responsible for the actual computational work that is done to generate some amount of text.

The Quad family of models are currently hosted through two different services, AWS Bedrock and the official Anthropik API. If you're inside this course, you're going to be using the Quad family of models through the AWS Bedrock service. Now, here's the point you really need to be aware of. These truly are different services.

They're accessed through different SDKs. They have different sources of documentation. So whenever you are looking up documentation or trying to understand how to use a model, just be sure that you're looking at resources specifically for AWS Bedrock.

### Lesson notes

When building applications with AI models, you need to understand the flow of data from user input to AI-generated response. Let's walk through how this works with AWS Bedrock and see what happens behind the scenes of a typical chat application.

### How Chat Applications Work

Imagine you're building a web app with a simple chat interface. A user types "Define quantum computing" and clicks send. Here's what actually happens:

![Chat interface with a message from "You" reading "Define quantum computing", a blank input box and a "Send" button.](images/a9c72daeb24f.png)

The user sees a clean interface, but there's a whole system working behind the scenes to generate that response.

![Chat app where the AI reply says quantum computing can solve some problems much faster than classical computers.](images/a284df9b084d.png)

### The Request Flow

When a user submits text, here's the journey that message takes:

![The user message going from the chat interface to the Bedrock client on your server, then to AWS Bedrock, described below.](images/b3679770256f.png)

1. User submits their message through your web interface
2. Your server receives the request containing that text
3. Your server uses the Bedrock client to make a request to AWS Bedrock
4. The request includes the user message and a model ID (like Claude Haiku or Claude Sonnet)
5. The chosen model processes the request and generates text
6. AWS Bedrock sends back an assistant message containing the generated response
7. Your server forwards this response back to the user's browser

![Round trip of "Define quantum computing" from a chat box through your server's Bedrock client to AWS Bedrock and back.](images/690c3eacfdc8.png)
