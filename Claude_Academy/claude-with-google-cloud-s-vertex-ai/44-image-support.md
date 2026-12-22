# Image support

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/image-support · 10 min

### Video: Image support

The next advanced capability of Claude that we are going to investigate is Claude's vision capabilities.

<!-- visual at 00:00 skipped: title card "Vision" -->

Whenever we send a user message off to Claude, we can optionally include images inside of the message. We can then ask Claude to do just about anything you can possibly imagine with these images. So we could ask Claude to tell us what is contained inside them.

We could ask Claude to compare different images. We can ask Claude to count different objects. Really, there's a lot of different possibilities here. The first thing I want you to understand around image handling is some of the different restrictions or requirements.

<!-- diagram from video at 00:05 -->
*(on screen at 00:05: slide "Image Handling", six bullets on the left ("one" and "multiple" in bold, the last bullet ends in a formula); on the right a dark code panel with the same code as the page block "import base64 …" below, without the `import base64` line, indented with two spaces, with the encode call split over three lines (`image_bytes = base64.standard_b64encode(` / `f.read()` / `).decode("utf-8")`) and no comma after `"type": "text"`)*

- Up to 100 images across all messages in a single request
- Max size of 5MB
- When sending **one** image max height/width of 8000px
- When sending **multiple** images, max height/width of 2000px
- Images can be included in base64 encoding, or a URL to the image
- Each image counts as a certain number of tokens: tokens = (width px × height px) / 750

We can send up to a hundred images across all the messages inside of a single request. There are some limitations around the size of each image and the height and width as well. And finally, you need to understand that whenever you send an image off to Claude, that is going to count for some number of tokens that you are going to be charged for.

There is an equation you can use to roughly calculate how many tokens you'll be charged for based upon the height and the width of the image in pixels. To send an image off to Claude, we are going to include yet another type of block inside of a user message.

This is an image block.

<!-- diagram from video at 01:06 -->
```mermaid
flowchart LR
    OS["Our Server"] -->|"User Message<br/>Image Block: #lt;Raw Image Data#gt;<br/>Text Block: What do you see in this image?"| C["Claude"]
    C -->|"Assistant Message<br/>Text Block: I see a tall tree..."| OS
```

We can attach multiple different image blocks inside of one single user message. Each image block is going to hold a reference to a single image. Inside this image block, we can attach either the raw image data, which is what I showed in this diagram over here on the right-hand side, or alternatively, we can provide a URL to a image that is hosted somewhere online.

<!-- diagram from video at 01:10 -->
*(on screen at 01:10: for a few seconds a second version of the slide "Image Handling", same six bullets, with a shorter code panel; only the lines that differ from the first version are shown here, the image block in between is unchanged)*

```python
with open("image.png", "rb") as f:
  image_bytes = f.read()

  # Text Block
  {"text": "What do you see in this image?"}
])
```

So now that we understand some of the technical limitations here and how we send the image off, there's something really important that I want to address right away. Whenever a engineer starts making use of images with Claude, well, I notice very often they start using prompts that are very simple, even kind of like the prompt I've got in this example right here.

The number one way to get a good results out of Claude when you are making use of images is to continue to have a strong focus on prompting techniques. So if you just throw a image off to Claude and then put in a very simple prompt, very often you are not going to get back a good result.

<!-- diagram from video at 01:56 -->
*(on screen at 01:56: slide "Prompting Techniques", two bullets on the left; on the right the conversation drawn in the next diagram, with a red X on the assistant message)*

- All the same prompting engineering techniques apply to images
- You can increase Claude’s vision accuracy by providing guidelines, analysis steps, or by using one-shot/multi-shot examples

<!-- diagram from video at 01:56 -->
```mermaid
flowchart LR
    CAP["Image has 12 marbles"] ~~~ UM
    subgraph UM["User Message"]
        I1["(photo of marbles)"]
        Q1["How many marbles are in this image?"]
    end
    UM --> C["Claude"]
    C --> AM["Assistant Message<br/>I count 13 marbles in this image"]
```

*(on screen: "Image has 12 marbles" is a caption above the message, not part of it; the answer 13 is marked with a red cross)*

For example, consider the conversation on the right-hand side, I put in an image with 12 marbles, I actually tested this by the way, and I asked it very simply, how many marbles are in this image? And sure enough, I got back an incorrect count of 13.

We can dramatically increase Claude's accuracy when working with images by using the same kind of prompting techniques that we've already learned earlier on inside this course. So techniques like providing guidelines, providing analysis steps, or by using one-shot or even multi-shot examples. So let me show you two ways in which we could very easily enhance this prompt and actually get back the correct result. And again, I actually tested this out and made sure that these examples, at least for me, worked as expected.

So the first thing we might do is provide a series of steps for Claude to go through in analyzing the image.

<!-- diagram from video at 02:46 -->
*(on screen at 02:46: the same photo of marbles in the user message, now with a longer prompt; the assistant message has a green check mark)*

```mermaid
flowchart LR
    subgraph UM["User Message"]
        Q1["Analyze this image of marbles and determine the exact count using this methodology:<br/>1. Begin by identifying each unique marble one at a time. Assign each a number as you identify it.<br/>2. Verify your result by counting with a different method. Start from the bottom-left corner and work row by row, from left to right.<br/>What is the exact, verified number of marbles in this image?"]
    end
    UM --> C["Claude"]
    C --> AM["Assistant Message<br/>I count 12 marbles in this image"]
```

Now, of course, this is only really going to work if we kind of already understand the content of the image that we're feeding into Claude. So in this scenario, I might ask Claude to first take a look and try to identify each individual marble and just count each of them one by one. And then ask it to recount a second time to verify the initial count and provide it a different mechanism or different strategy for counting the number of marbles.

And then finally, at the bottom, I ask, okay, now let's kind of compare those two different counts and figure out what the correct answer is. So by providing a more sophisticated prompt, I was able to get results with a correct count of 12 marbles. Another technique we might use here is one-shot or multi-shot prompting. So here's how that would work.

<!-- diagram from video at 03:31 -->
*(on screen at 03:31: one user message with four parts, top to bottom: a photo of dark marbles, a text part, the photo of colourful marbles from before, a text part; the assistant message has a green check mark)*

```mermaid
flowchart LR
    subgraph UM["User Message"]
        T1["The image above has 11 marbles in it."]
        T2["How many marbles are in this image?"]
    end
    UM --> C["Claude"]
    C --> AM["Assistant Message<br/>I count 12 marbles in this image"]
```

Inside of my user message, I can alternate the presence of a image part and a text part. So in this scenario, I have a image part up here, a text part underneath it, and then another image, and then a text part. In the initial pair, I provide an image with 11 marbles and then say very plainly, the image above has 11 marbles inside of it. Providing an example like this can easily improve Claude's accuracy when it goes to tackle your image later on.

As usual, I would like to test out this feature in Claude inside of a Jupyter notebook, but this time around, we're going to have a little bit more complicated example. And I want you to understand the scenario that we're going to walk through here inside of our notebook ahead of time by showing you a quick diagram. All right. So here is a sample use case of how we might use Claude's image support capability.

<!-- diagram from video at 04:18 -->
*(on screen at 04:18: slide "Fire Risk Assessments", three bullets on the left ("Solution:" in bold); on the right a satellite photo of a house surrounded by trees, with three labels that each point at the photo with an arrow: "Dense, close packed trees", "Difficult access to residence", "Branches overhanging residence")*

- In some parts of the US, home fire insurance companies requires homeowners to trim or remove trees around the residence
- Sending an inspector out to each property would be expensive
- **Solution:** get high resolution, up-to-date satellite imagery, ask Claude for a fire risk assessment

So in case you're not aware, in many parts of the United States, we have really bad wildfire problems, where wildfire will begin, sweep through an area, and burn down a ton of houses. And because this is a very common risk, a lot of people want fire insurance to insure their home in case it gets burned down. But these insurers are very much aware that a house can absolutely be burned down tomorrow or next year or very shortly. So these insurers will very often require a homeowner who wants to insure their home to trim trees or even cut trees down entirely around their house.

Now, the insurer needs to actually verify and make sure that the homeowner is taking care of the trees appropriately. But to verify that, they might have to send out a person to inspect each property and probably do that inspection maybe once every year or once every two years. That would become expensive really, really quickly. So one way that we could automate this process is by getting high-resolution, up-to-date satellite imagery and then feed it into Claude and ask Claude for a fire risk assessment.

We might ask Claude in particular to try to detect the main residence on the property. So in other words, inside of a satellite image of a property, find the main home that is presumably insured. And then take a look for maybe tree branches that are overhanging the residence, which is a very common risk of fire. Maybe try to gauge how difficult it is for fire services to actually access the residence.

So make sure, in other words, there's kind of a clear path to get to the home. And also take a look at the trees around the home and make sure that they are not too closely or tightly packed, which in its own right could be a fire risk as well. All right, so let's go over to Notebook and see how we could implement this. I'm inside of a new Notebook called 002 Images.

<!-- diagram from video at 05:47 -->
*(on screen at 05:47: notebook `002_images.ipynb` with two collapsed cells, `# Load env variables and create client` and `# Helper functions`, then a cell that starts with `# Fire risk assessment prompt` and `prompt = """`. The string is the same text as the page block "Analyze the attached satellite image …" below (long lines are cut off at the right edge of the window), with one more line at the end of step 1, shown here; the narrator scrolls through the cell until 07:02, where an empty cell `# TODO: Read image data, feed into Claude` follows)*

```text
   Describe the residence's location relative to property boundaries and other features.
```

Inside of here, I have already put together a starter prompt for us. Now, notice that this prompt is highly detailed and walks Claude through different points or different ideas that I want analyzed inside the image. I could have written out a very simple prompt of something like, provide a fire risk score based upon the satellite image of this property, and just left it there.

But I can almost guarantee you I would not get a good result. So instead, I applied some of the different prompt engineering techniques we have learned about previously, and I provided a series of different analysis steps for Claude to go through. Step one, first, find the actual primary residence inside of the satellite photo.

Step two, take a look at the tree density. Then take a look at the ability for fire services to actually access the property. Take a look at how many trees or specifically branches are overhanging the roof, which is a very common fire risk. And then finally, assign a fire risk rating based upon all these different qualities.

And I provide some criteria on helping it decide whether it should be a 1, 2, 3, or 4. And then finally, at the very bottom, write a one-sentence summary for each with a final score. So that's our prompt. I'm going to make sure I run that cell.

And then let's go down here to the bottom, and we're going to write out some code to read in a sample image and feed it into Claude with that prompt and see what kind of result we can see. One other quick item. Attached to this lecture, you will find a zip archive called images.zip.

Make sure you extract that archive and place the images directory into the same folder as your notebook. This folder contains some different satellite imagery of different houses with some number of trees around it.

<!-- diagram from video at 07:24 -->
*(on screen at 07:24: the file explorer of the editor with the `images` folder open; the narrator clicks `prop1.png`, `prop2.png` and `prop3.png`, each opens as a satellite photo of a house with trees and lawn around it)*

```text
images
  prop1.png
  prop2.png
  prop3.png
  prop4.png
  prop5.png
  prop6.png
  prop7.png
.env
001_thinking.ipynb
002_images.ipynb
```

So, for example, image 1 has a house with definitely a good amount of tree overhang. Image 2 has definitely a lot less trees, but they're still a little bit close tree right here to the property.

And you can go through the rest and just verify that, yeah, we've definitely got some satellite imagery here. So our goal is going to be to send these different images into Claude and get a fire score rating for each. Back inside of my notebook, I'm going to first begin by opening up an image file and converting its contents into base64. So I'll do a with open.

In the images directory, I'm going to look for image 7 specifically. And I'm using that image in particular because it is absolutely surrounded by trees. So here's prop7.png.

<!-- visual at 08:03 skipped: preview of the image file images/prop7.png, a satellite photo of a house completely surrounded by trees -->

As you can see, definitely a lot of issues with fire here.

I'm going to get the image bytes as base64, standard underscore b64, and code. I'm going to pass in f.read, and I'll decode into utf-8. I'm then going to add in an empty list of messages. I'll add a user message into it.

And this message that I'm adding in is going to have two separate blocks. It is first going to have an image block, exactly with the structure that you see right here.

<!-- visual at 08:43 skipped: the slide "Image Handling" again for a moment, same illustration as at 00:05 -->

And then we'll have a text block. And the text block is going to contain the actual directions that I want to feed into Claude.

So I will add in first a dictionary to represent the image block. So a type of image with a nested dictionary assigned to source that has a type of base64, a media underscore type of image slash png, and data that's going to be the image bytes, encoded as base64. Then after that dictionary, I'll add in my actual prompt.

So I'll give this a type of text. And then the prompt that I want to send in, I assign to the prompt variable right there. So I'll do a text of prompt. All right, finally, I'll call chat and pass in my list of messages.

<!-- diagram from video at 09:28 -->
*(on screen at 09:28: the finished last cell of `002_images.ipynb`)*

```python
# TODO: Read image data, feed into Claude
with open("images/prop7.png", "rb") as f:
    image_bytes = base64.standard_b64encode(f.read()).decode('utf-8')

messages = []

add_user_message(messages, [
    {
        "type": "image",
        "source": {
            "type": "base64",
            "media_type": "image/png",
            "data": image_bytes
        }
    },
    {
        "type": "text",
        "text": prompt
    }
])

chat(messages)
```

I'm going to run this and let's see what we get. Looking at the response, I'm going to scroll down to the very bottom and I should see a fire risk rating. In this case, I got a fire risk of high or a score in particular of three.

<!-- diagram from video at 09:43 -->
*(on screen at 09:43: the end of the cell output, the printed message object; the beginning of the output is scrolled out of view; the narrator selects "3 (High Risk)")*

```text
appears to be a light-colored structure with an L-shaped or irregular roof layout, positioned
centrally within the property and surrounded by dense vegetation on all sides.\n\n2. **Tree
overhang analysis**: There are multiple trees with canopies that extend directly over portions
of the roof, with approximately 25-50% of the roof area covered by overhanging branches,
particularly along what appears to be the eastern and northern sides of the structure.\n\n3.
**Fire risk assessment**: The overhanging trees create multiple potential ember catch points
on the roof, and the dense vegetation surrounding the structure forms continuous fuel paths
that could allow fire to spread directly to the building.\n\n4. **Defensible space
identification**: The trees appear to connect to form a nearly continuous canopy over and
around the home, with minimal visible breaks in vegetation, creating potential fuel ladders
from the surrounding forest to the structure itself.\n\n5. **Fire risk rating**: 3 (High Risk)
- The property shows significant tree overhang covering approximately 25-50% of the roof,
connected tree canopies surrounding the structure, multiple points of vulnerability from
overhanging branches, and limited defensible space between the forest and the building.',
type='text')], model='claude-3-7-sonnet-20250219', role='assistant', stop_reason='end_turn',
stop_sequence=None, type='message', usage=Usage(cache_creation_input_tokens=0,
cache_read_input_tokens=0, input_tokens=2041, output_tokens=273, server_tool_use=None))
```

So I think Claude did a pretty reasonable job of evaluating all the trees around the main property and deciding that, yeah, there's probably going to be an issue here.

Before we move on, there is one last thing I want to remind you around images. Getting good results out of Claude when feeding images in all comes down to your prompting technique. Just as we examined a lot of different ways of improving your prompt when using plain text, those same techniques apply to the world of images as well. So I would really encourage you to always make sure that you put together a very well-developed and well-evaluated prompt.

Because if you rely upon simple prompts like what I'm putting in right here, it's probably not going to work quite as well as you might expect.

<!-- visual at 10:02 skipped: the slide "Prompting Techniques" again, same illustration as at 01:56 -->

### Lesson notes

Download `images.zip` from the Downloads section at the end of this lesson, unzip it, and put the `images` folder in the same folder as your code. The notebooks for this course aren't available here.

Claude's vision capabilities let you include images in your messages and ask Claude to analyze them in sophisticated ways. You can ask Claude to describe image contents, compare multiple images, count objects, or perform complex visual analysis tasks.

### Image Handling Basics

![A slide with an older version of the image limits and token formula listed below, beside the base64 image block code also shown below.](images/c7b1cb42c0c5.png)

When working with images in Claude, you need to understand several key limitations:

- Up to 100 images across all messages in a single request
- Max size of 10MB per image, measured after base64 encoding
- When sending one image: max height/width of 8000px
- When sending multiple images: max height/width of 2000px
- Images can be included as base64 encoding only
- Each image counts as tokens based on dimensions: `tokens = ⌈width / 28⌉ × ⌈height / 28⌉`

To include an image, you add an image block to your user message alongside text blocks. Here's the structure:

```python
import base64

with open("image.png", "rb") as f:
    image_bytes = base64.standard_b64encode(
        f.read()
    ).decode("utf-8")

add_user_message(messages, [
    # Image Block
    {
        "type": "image",
        "source": {
            "type": "base64",
            "media_type": "image/png",
            "data": image_bytes,
        }
    },
    # Text Block
    {
        "type": "text",
        "text": "What do you see in this image?"
    }
])
```

### Message Flow

![User message with an image block of raw image data and a text block to Claude, whose reply begins "I see a tall tree".](images/89621a94c5d8.png)

The conversation works just like text-only interactions. Your server sends a user message containing both image and text blocks to Claude, and Claude responds with a text message analyzing the image.

### Prompting Techniques

![User message with a photo of 12 marbles and the counting question, then Claude's reply of 13 marbles marked with a red X.](images/7822fde09008.png)

The most important thing to understand about Claude's vision capabilities is that good prompting techniques are absolutely critical. Simple prompts often produce poor results, even with clear images.

For example, asking "How many marbles are in this image?" with an image containing 12 marbles might return an incorrect count of 13. You can dramatically improve accuracy by applying the same prompting engineering techniques you'd use for text:

- Providing detailed guidelines and analysis steps
- Using one-shot or multi-shot examples
- Breaking down complex tasks into smaller steps

#### Step-by-Step Analysis

![A marble photo and the step-by-step counting prompt go to Claude, whose reply "I count 12 marbles in this image" is correct.](images/5cd168f34e55.png)

Instead of a simple question, provide Claude with a methodology:

```
Analyze this image of marbles and determine the exact count using this methodology:
1. Begin by identifying each unique marble one at a time. Assign each a number as you identify it.
2. Verify your result by counting with a different method. Start from the bottom-left corner and work row by row, from left to right.

What is the exact, verified number of marbles in this image?
```



This structured approach helps Claude get the correct count of 12 marbles.

#### One-Shot Examples

![An example photo labeled as 11 marbles, then a target photo; Claude correctly replies "I count 12 marbles in this image".](images/9b02f763819d.png)

You can also use one-shot prompting by including multiple image-text pairs in a single message:

```
[Image of 11 marbles]
The image above has 11 marbles in it.

[Image of 12 marbles]  
How many marbles are in this image?
```



Providing an example significantly improves Claude's accuracy on the target image.

### Real-World Example: Fire Risk Assessment

![Annotated satellite photo of a house surrounded by dense trees, with arrows marking the three risk features listed below.](images/d71061d0c67d.png)

Here's a practical application: automating fire risk assessments for home insurance. Insurance companies often require homeowners to trim trees around their property to reduce wildfire risk. Instead of sending inspectors to each property, you can use satellite imagery with Claude.

The system analyzes satellite images to identify:

- Dense, close-packed trees near the residence
- Difficult access routes for emergency services
- Branches overhanging the residence

Rather than a simple prompt like "provide a fire risk score," you create a detailed analysis framework:

```
Analyze the attached satellite image of a property with these specific steps:

1. Residence identification: Locate the primary residence on the property by looking for:
   - The largest roofed structure
   - Typical residential features (driveway connection, regular geometry)
   - Distinction from other structures (garages, sheds, pools)

2. Tree overhang analysis: Examine all trees near the primary residence:
   - Identify any trees whose canopy extends directly over any portion of the roof
   - Estimate the percentage of roof covered by overhanging branches (0-25%, 25-50%, 50-75%, 75%+)
   - Note particularly dense areas of overhang

3. Fire risk assessment: For any overhanging trees, evaluate:
   - Potential wildfire vulnerability (ember catch points, continuous fuel paths to structure)
   - Proximity to chimneys, vents, or other roof openings if visible
   - Areas where branches create a "bridge" between wildland vegetation and the structure

4. Defensible space identification: Assess the property's overall vegetative structure:
   - Identify if trees connect to form a continuous canopy over or near the home
   - Note any obvious fuel ladders (vegetation that can carry fire from ground to tree to roof)

5. Fire risk rating: Based on your analysis, assign a Fire Risk Rating from 1-4:
   - Rating 1 (Low Risk): No tree branches overhanging the roof, good defensible space around
   - Rating 2 (Moderate Risk): Minimal overhang (<25% of roof), some separation between tree canopies
   - Rating 3 (High Risk): Significant overhang (25-50% of roof), connected tree canopies, multiple points of vulnerability
   - Rating 4 (Severe Risk): Extensive overhang (>50% of roof), dense vegetation against structure

For each item above (1-5), write one sentence summarizing your findings, with your final response being the numerical rating.
```



This comprehensive prompt guides Claude through a systematic analysis, resulting in accurate and actionable fire risk assessments. When tested with a heavily tree-covered property, Claude correctly identified it as a "3 (High Risk)" due to significant tree overhang and connected canopies around the structure.

The key takeaway is that Claude's vision capabilities are powerful, but they require the same careful prompt engineering you'd use for any complex task. Invest time in creating detailed, structured prompts rather than relying on simple questions.

### Downloads

- Sample images (images.zip)Contains the images folder, with seven satellite images of houses.[Download](https://academy.claude.com/assets/v1/images-b6f3ouqk.zip)
