# Prompt Caching and Context Optimization
> CCAR-P — Domain 2: Claude Models, Prompting & Context Engineering (13%)
> (See also `_Certified_General_Core/Prompting-Fundamentals.md` and `_Certified_General_Core/Context-Window-Management-Basics.md` for shared basics)

## Key tasks

Model selection trade-offs, system prompt design, prompt engineering techniques, token optimization, caching

## Watch for

- **Prompt caching:** place *static* content (system prompt, policy docs) **before** dynamic content to maximize cache hits → reduces both latency and cost

## Sample Q Patterns

- **Caching trap:** truncation or model downgrade are distractors — correct answer places static content first and enables **prompt caching**
</content>
