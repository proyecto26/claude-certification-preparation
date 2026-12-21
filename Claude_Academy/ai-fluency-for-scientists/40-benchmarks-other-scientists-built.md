# Learn from other scientists: the benchmarks they built

> Source: https://academy.claude.com/courses/ai-fluency-for-scientists/benchmarks-other-scientists-built · 2 min

Other scientists have built benchmarks from their own work, and their choices can improve yours.

Here are two examples. As you read, notice what one item asks for and how the team knows the right answer.

### Read the summaries



#### Can an agent pull the right virus sequences?

**A team of biology researchers.**

This team wrote 120 realistic requests for virus sequences and checked the correct count for each by hand. Scores varied widely between AI agents, and between runs of the same agent. So they built a tool that fetches the data the same way every time. With it, every agent scored above 90%.

One of the researchers is now at Anthropic.

[Read the full post](https://www.anthropic.com/research/agents-in-biology)



#### Questions that the data can answer

**Anthropic’s science team.**

BioMysteryBench has 99 questions written by experts, such as which gene was knocked out in a set of samples. Each answer comes from a known fact about the data, not from a scientist’s opinion. Only the final answer is graded, so Claude can use any method. Up to five experts tried each question, which gives a human score to compare with.

[Read the full post](https://www.anthropic.com/research/Evaluating-Claude-For-Bioinformatics-With-BioMysteryBench)
