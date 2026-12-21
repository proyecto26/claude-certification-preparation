# Try It Out: Next Token Prediction

> Source: https://academy.claude.com/courses/ai-capabilities-and-limitations/try-it-out · 5 min

*(Interactive exercise on the course page. The widget labels below are kept as rendered on the page.)*

Simulation: build a Markov chain text predictor step by step, from phone-style autocomplete through training a transition matrix, sampling words, scaling up data, and tuning temperature, top-k, and top-p, then compare the process to how language models sample next tokens.

### Text Your Friend Markov

The 100% interpretable next-token generator

#### Send a Text

Long ago, my friends and I would play this game where you'd grab your phone and craft a message to a friend using only the recommended next words. Maybe you did this too.

Here's a simulator that was "trained" on a bit of content. Have a play!

hey does anyone know how to fix the build

|

we

the

that

*(interactive: all states captured from the page)*

#### Send a Text — after picking a first word (the next suggestions; the chain continues as long as you keep picking)

Pick "we": hey does anyone know how to fix the build | i think we — next: should · need · present · ↻ start over

Pick "the": hey does anyone know how to fix the build | i think the — next: team · design · new · ↻ start over

Pick "that": hey does anyone know how to fix the build | i think that — next: sounds · would · explains · ↻ start over

#### Send a Text — picking on (every word the chain can reach)

*(editor: the suggestions depend only on the last word picked (checked on the page: "the" after "that explains why" offers the same words as "the" picked first), so each word is listed once, at the first place it can be reached; picking it anywhere else gives the same suggestions)*

Pick "should": hey does anyone know how to fix the build | i think we should — next: add · probably · split · ↻ start over

Pick "need": hey does anyone know how to fix the build | i think we need — next: to · better · a · ↻ start over

Pick "present": hey does anyone know how to fix the build | i think we present — next: results · ↻ start over

Pick "team": hey does anyone know how to fix the build | i think the team — next: password · retrospective · member · ↻ start over

Pick "design": hey does anyone know how to fix the build | i think the design — next: files · review · problem · ↻ start over

Pick "new": hey does anyone know how to fix the build | i think the new — next: hire · cafe · users · ↻ start over

Pick "sounds": hey does anyone know how to fix the build | i think that sounds — next: good · like · more · ↻ start over

Pick "would": hey does anyone know how to fix the build | i think that would — next: you · prevent · require · ↻ start over

Pick "explains": hey does anyone know how to fix the build | i think that explains — next: why · ↻ start over

Pick "add": hey does anyone know how to fix the build | i think we should add — next: more · caching · log · ↻ start over

Pick "probably": hey does anyone know how to fix the build | i think we should probably — next: ship · wait · set · ↻ start over

Pick "split": hey does anyone know how to fix the build | i think we should split — next: it · ↻ start over

Pick "to": hey does anyone know how to fix the build | i think we need to — next: be · update · me · ↻ start over

Pick "better": hey does anyone know how to fix the build | i think we need better — next: error · branching · monitoring · ↻ start over

Pick "a": hey does anyone know how to fix the build | i think we need a — next: dentist · recurring · security · ↻ start over

Pick "results": hey does anyone know how to fix the build | i think we present results — next: are · ↻ start over

Pick "password": hey does anyone know how to fix the build | i think the team password — next: manager · ↻ start over

Pick "retrospective": hey does anyone know how to fix the build | i think the team retrospective — next: raised · ↻ start over

Pick "member": hey does anyone know how to fix the build | i think the team member — next: No predictions — end of chain · ↻ start over

Pick "files": hey does anyone know how to fix the build | i think the design files — next: live · ↻ start over

Pick "review": hey does anyone know how to fix the build | i think the design review — next: my · is · feedback · ↻ start over

Pick "problem": hey does anyone know how to fix the build | i think the design problem — next: is · ↻ start over

Pick "hire": hey does anyone know how to fix the build | i think the new hire — next: was · ↻ start over

Pick "cafe": hey does anyone know how to fix the build | i think the new cafe — next: downstairs · ↻ start over

Pick "users": hey does anyone know how to fix the build | i think the new users — next: No predictions — end of chain · ↻ start over

Pick "good": hey does anyone know how to fix the build | i think that sounds good — next: to · point · in · ↻ start over

Pick "like": hey does anyone know how to fix the build | i think that sounds like — next: a · ↻ start over

Pick "more": hey does anyone know how to fix the build | i think that sounds more — next: careful · tests · realistic · ↻ start over

Pick "you": hey does anyone know how to fix the build | i think that would you — next: paste · change · dont · ↻ start over

Pick "prevent": hey does anyone know how to fix the build | i think that would prevent — next: a · ↻ start over

Pick "require": hey does anyone know how to fix the build | i think that would require — next: a · ↻ start over

Pick "why": hey does anyone know how to fix the build | i think that explains why — next: the · ↻ start over

Pick "caching": hey does anyone know how to fix the build | i think we should add caching — next: for · ↻ start over

Pick "log": hey does anyone know how to fix the build | i think we should add log — next: levels · ↻ start over

Pick "ship": hey does anyone know how to fix the build | i think we should probably ship — next: it · variant · ↻ start over

Pick "wait": hey does anyone know how to fix the build | i think we should probably wait — next: for · ↻ start over

Pick "set": hey does anyone know how to fix the build | i think we should probably set — next: up · ↻ start over

Pick "it": hey does anyone know how to fix the build | i think we should split it — next: might · off · today · ↻ start over

Pick "be": hey does anyone know how to fix the build | i think we need to be — next: a · more · out · ↻ start over

Pick "update": hey does anyone know how to fix the build | i think we need to update — next: our · the · ↻ start over

Pick "me": hey does anyone know how to fix the build | i think we need to me — next: check · ↻ start over

Pick "error": hey does anyone know how to fix the build | i think we need better error — next: message · handling · ↻ start over

Pick "branching": hey does anyone know how to fix the build | i think we need better branching — next: strategy · ↻ start over

Pick "monitoring": hey does anyone know how to fix the build | i think we need better monitoring — next: alert · ↻ start over

Pick "dentist": hey does anyone know how to fix the build | i think we need a dentist — next: appointment · ↻ start over

Pick "recurring": hey does anyone know how to fix the build | i think we need a recurring — next: meeting · ↻ start over

Pick "security": hey does anyone know how to fix the build | i think we need a security — next: vulnerability · ↻ start over

Pick "are": hey does anyone know how to fix the build | i think we present results are — next: not · invited · blocking · ↻ start over

Pick "manager": hey does anyone know how to fix the build | i think the team password manager — next: No predictions — end of chain · ↻ start over

Pick "raised": hey does anyone know how to fix the build | i think the team retrospective raised — next: some · ↻ start over

Pick "live": hey does anyone know how to fix the build | i think the design files live — next: No predictions — end of chain · ↻ start over

Pick "my": hey does anyone know how to fix the build | i think the design review my — next: pull · ↻ start over

Pick "is": hey does anyone know how to fix the build | i think the design review is — next: too · not · broken · ↻ start over

Pick "feedback": hey does anyone know how to fix the build | i think the design review feedback — next: was · ↻ start over

Pick "was": hey does anyone know how to fix the build | i think the new hire was — next: so · a · very · ↻ start over

Pick "downstairs": hey does anyone know how to fix the build | i think the new cafe downstairs — next: No predictions — end of chain · ↻ start over

Pick "point": hey does anyone know how to fix the build | i think that sounds good point — next: we · ↻ start over

Pick "in": hey does anyone know how to fix the build | i think that sounds good in — next: the · production · staging · ↻ start over

Pick "careful": hey does anyone know how to fix the build | i think that sounds more careful — next: about · ↻ start over

Pick "tests": hey does anyone know how to fix the build | i think that sounds more tests — next: before · alone · ↻ start over

Pick "realistic": hey does anyone know how to fix the build | i think that sounds more realistic — next: No predictions — end of chain · ↻ start over

Pick "paste": hey does anyone know how to fix the build | i think that would you paste — next: the · ↻ start over

Pick "change": hey does anyone know how to fix the build | i think that would you change — next: No predictions — end of chain · ↻ start over

Pick "dont": hey does anyone know how to fix the build | i think that would you dont — next: break · ↻ start over

Pick "for": hey does anyone know how to fix the build | i think we should add caching for — next: the · this · a · ↻ start over

Pick "levels": hey does anyone know how to fix the build | i think we should add log levels — next: and · ↻ start over

Pick "variant": hey does anyone know how to fix the build | i think we should probably ship variant — next: b · ↻ start over

Pick "up": hey does anyone know how to fix the build | i think we should probably set up — next: a · to · on · ↻ start over

Pick "might": hey does anyone know how to fix the build | i think we should split it might — next: be · ↻ start over

Pick "off": hey does anyone know how to fix the build | i think we should split it off — next: after · by · at · ↻ start over

Pick "today": hey does anyone know how to fix the build | i think we should split it today — next: No predictions — end of chain · ↻ start over

Pick "out": hey does anyone know how to fix the build | i think we need to be out — next: tomorrow · ↻ start over

Pick "our": hey does anyone know how to fix the build | i think we need to update our — next: dependencies · ↻ start over

Pick "check": hey does anyone know how to fix the build | i think we need to me check — next: the · with · before · ↻ start over

Pick "message": hey does anyone know how to fix the build | i think we need better error message — next: No predictions — end of chain · ↻ start over

Pick "handling": hey does anyone know how to fix the build | i think we need better error handling — next: No predictions — end of chain · ↻ start over

Pick "strategy": hey does anyone know how to fix the build | i think we need better branching strategy — next: No predictions — end of chain · ↻ start over

Pick "alert": hey does anyone know how to fix the build | i think we need better monitoring alert — next: went · ↻ start over

Pick "appointment": hey does anyone know how to fix the build | i think we need a dentist appointment — next: No predictions — end of chain · ↻ start over

Pick "meeting": hey does anyone know how to fix the build | i think we need a recurring meeting — next: for · went · ↻ start over

Pick "vulnerability": hey does anyone know how to fix the build | i think we need a security vulnerability — next: No predictions — end of chain · ↻ start over

Pick "not": hey does anyone know how to fix the build | i think we present results are not — next: catching · sustainable · working · ↻ start over

Pick "invited": hey does anyone know how to fix the build | i think we present results are invited — next: No predictions — end of chain · ↻ start over

Pick "blocking": hey does anyone know how to fix the build | i think we present results are blocking — next: the · ↻ start over

Pick "some": hey does anyone know how to fix the build | i think the team retrospective raised some — next: weird · user · of · ↻ start over

Pick "pull": hey does anyone know how to fix the build | i think the design review my pull — next: request · ↻ start over

Pick "too": hey does anyone know how to fix the build | i think the design review is too — next: frequent · slow · long · ↻ start over

Pick "broken": hey does anyone know how to fix the build | i think the design review is broken — next: again · ↻ start over

Pick "so": hey does anyone know how to fix the build | i think the new hire was so — next: confused · ↻ start over

Pick "very": hey does anyone know how to fix the build | i think the new hire was very — next: helpful · ↻ start over

Pick "production": hey does anyone know how to fix the build | i think that sounds good in production — next: No predictions — end of chain · ↻ start over

Pick "staging": hey does anyone know how to fix the build | i think that sounds good in staging — next: environment · ↻ start over

Pick "about": hey does anyone know how to fix the build | i think that sounds more careful about — next: how · a · ↻ start over

Pick "before": hey does anyone know how to fix the build | i think that sounds more tests before — next: end · shipping · making · ↻ start over

Pick "alone": hey does anyone know how to fix the build | i think that sounds more tests alone — next: are · ↻ start over

Pick "break": hey does anyone know how to fix the build | i think that would you dont break — next: the · ↻ start over

Pick "this": hey does anyone know how to fix the build | i think we should add caching for this — next: error · merge · look · ↻ start over

Pick "and": hey does anyone know how to fix the build | i think we should add log levels and — next: it · slow · filter · ↻ start over

Pick "b": hey does anyone know how to fix the build | i think we should probably ship variant b — next: test · performed · ↻ start over

Pick "on": hey does anyone know how to fix the build | i think we should probably set up on — next: the · this · mobile · ↻ start over

Pick "after": hey does anyone know how to fix the build | i think we should split it off after — next: the · ↻ start over

Pick "by": hey does anyone know how to fix the build | i think we should split it off by — next: one · environment · ↻ start over

Pick "at": hey does anyone know how to fix the build | i think we should split it off at — next: midnight · trunk · ↻ start over

Pick "tomorrow": hey does anyone know how to fix the build | i think we need to be out tomorrow — next: for · ↻ start over

Pick "dependencies": hey does anyone know how to fix the build | i think we need to update our dependencies — next: No predictions — end of chain · ↻ start over

Pick "with": hey does anyone know how to fix the build | i think we need to me check with — next: the · this · kubernetes · ↻ start over

Pick "went": hey does anyone know how to fix the build | i think we need better monitoring alert went — next: well · smoothly · off · ↻ start over

Pick "catching": hey does anyone know how to fix the build | i think we present results are not catching — next: these · ↻ start over

Pick "sustainable": hey does anyone know how to fix the build | i think we present results are not sustainable — next: No predictions — end of chain · ↻ start over

Pick "working": hey does anyone know how to fix the build | i think we present results are not working — next: correctly · ↻ start over

Pick "weird": hey does anyone know how to fix the build | i think the team retrospective raised some weird — next: numbers · ↻ start over

Pick "user": hey does anyone know how to fix the build | i think the team retrospective raised some user — next: testing · reported · ↻ start over

Pick "of": hey does anyone know how to fix the build | i think the team retrospective raised some of — next: day · merging · bugs · ↻ start over

Pick "request": hey does anyone know how to fix the build | i think the design review my pull request — next: before · validation · ↻ start over

Pick "frequent": hey does anyone know how to fix the build | i think the design review is too frequent — next: but · ↻ start over

Pick "slow": hey does anyone know how to fix the build | i think the design review is too slow — next: test · ↻ start over

Pick "long": hey does anyone know how to fix the build | i think the design review is too long — next: again · to · ↻ start over

Pick "again": hey does anyone know how to fix the build | i think the design review is broken again — next: No predictions — end of chain · ↻ start over

Pick "confused": hey does anyone know how to fix the build | i think the new hire was so confused — next: No predictions — end of chain · ↻ start over

Pick "helpful": hey does anyone know how to fix the build | i think the new hire was very helpful — next: No predictions — end of chain · ↻ start over

Pick "environment": hey does anyone know how to fix the build | i think that sounds good in staging environment — next: No predictions — end of chain · ↻ start over

Pick "how": hey does anyone know how to fix the build | i think that sounds more careful about how — next: we · critical · this · ↻ start over

Pick "end": hey does anyone know how to fix the build | i think that sounds more tests before end — next: of · ↻ start over

Pick "shipping": hey does anyone know how to fix the build | i think that sounds more tests before shipping — next: No predictions — end of chain · ↻ start over

Pick "making": hey does anyone know how to fix the build | i think that sounds more tests before making — next: changes · ↻ start over

Pick "merge": hey does anyone know how to fix the build | i think we should add caching for this merge — next: conflict · ↻ start over

Pick "look": hey does anyone know how to fix the build | i think we should add caching for this look — next: right · ↻ start over

Pick "filter": hey does anyone know how to fix the build | i think we should add log levels and filter — next: appropriately · ↻ start over

Pick "test": hey does anyone know how to fix the build | i think we should probably ship variant b test — next: suite · groups · results · ↻ start over

Pick "performed": hey does anyone know how to fix the build | i think we should probably ship variant b performed — next: significantly · ↻ start over

Pick "mobile": hey does anyone know how to fix the build | i think we should probably set up on mobile — next: only · ↻ start over

Pick "one": hey does anyone know how to fix the build | i think we should split it off by one — next: error · of · ↻ start over

Pick "midnight": hey does anyone know how to fix the build | i think we should split it off at midnight — next: No predictions — end of chain · ↻ start over

Pick "trunk": hey does anyone know how to fix the build | i think we should split it off at trunk — next: based · ↻ start over

Pick "kubernetes": hey does anyone know how to fix the build | i think we need to me check with kubernetes — next: No predictions — end of chain · ↻ start over

Pick "well": hey does anyone know how to fix the build | i think we need better monitoring alert went well — next: today · ↻ start over

Pick "smoothly": hey does anyone know how to fix the build | i think we need better monitoring alert went smoothly — next: overall · ↻ start over

Pick "these": hey does anyone know how to fix the build | i think we present results are not catching these — next: bugs · ↻ start over

Pick "correctly": hey does anyone know how to fix the build | i think we present results are not working correctly — next: No predictions — end of chain · ↻ start over

Pick "numbers": hey does anyone know how to fix the build | i think the team retrospective raised some weird numbers — next: No predictions — end of chain · ↻ start over

Pick "testing": hey does anyone know how to fix the build | i think the team retrospective raised some user testing — next: and · ↻ start over

Pick "reported": hey does anyone know how to fix the build | i think the team retrospective raised some user reported — next: the · ↻ start over

Pick "day": hey does anyone know how to fix the build | i think the team retrospective raised some of day — next: No predictions — end of chain · ↻ start over

Pick "merging": hey does anyone know how to fix the build | i think the team retrospective raised some of merging — next: No predictions — end of chain · ↻ start over

Pick "bugs": hey does anyone know how to fix the build | i think the team retrospective raised some of bugs — next: first · ↻ start over

Pick "validation": hey does anyone know how to fix the build | i think the design review my pull request validation — next: is · middleware · ↻ start over

Pick "but": hey does anyone know how to fix the build | i think the design review is too frequent but — next: biweekly · nothing · ↻ start over

Pick "critical": hey does anyone know how to fix the build | i think that sounds more careful about how critical — next: bugs · is · we · ↻ start over

Pick "changes": hey does anyone know how to fix the build | i think that sounds more tests before making changes — next: No predictions — end of chain · ↻ start over

Pick "conflict": hey does anyone know how to fix the build | i think we should add caching for this merge conflict — next: No predictions — end of chain · ↻ start over

Pick "right": hey does anyone know how to fix the build | i think we should add caching for this look right — next: to · ↻ start over

Pick "appropriately": hey does anyone know how to fix the build | i think we should add log levels and filter appropriately — next: No predictions — end of chain · ↻ start over

Pick "suite": hey does anyone know how to fix the build | i think we should probably ship variant b test suite — next: takes · ↻ start over

Pick "groups": hey does anyone know how to fix the build | i think we should probably ship variant b test groups — next: No predictions — end of chain · ↻ start over

Pick "significantly": hey does anyone know how to fix the build | i think we should probably ship variant b performed significantly — next: better · ↻ start over

Pick "only": hey does anyone know how to fix the build | i think we should probably set up on mobile only — next: No predictions — end of chain · ↻ start over

Pick "based": hey does anyone know how to fix the build | i think we should split it off at trunk based — next: development · ↻ start over

Pick "overall": hey does anyone know how to fix the build | i think we need better monitoring alert went smoothly overall — next: No predictions — end of chain · ↻ start over

Pick "first": hey does anyone know how to fix the build | i think the team retrospective raised some of bugs first — next: search · ↻ start over

Pick "middleware": hey does anyone know how to fix the build | i think the design review my pull request validation middleware — next: No predictions — end of chain · ↻ start over

Pick "biweekly": hey does anyone know how to fix the build | i think the design review is too frequent but biweekly — next: works · ↻ start over

Pick "nothing": hey does anyone know how to fix the build | i think the design review is too frequent but nothing — next: major · ↻ start over

Pick "takes": hey does anyone know how to fix the build | i think we should probably ship variant b test suite takes — next: too · ↻ start over

Pick "development": hey does anyone know how to fix the build | i think we should split it off at trunk based development — next: No predictions — end of chain · ↻ start over

Pick "search": hey does anyone know how to fix the build | i think the team retrospective raised some of bugs first search — next: with · functionality · ↻ start over

Pick "works": hey does anyone know how to fix the build | i think the design review is too frequent but biweekly works — next: fine · ↻ start over

Pick "major": hey does anyone know how to fix the build | i think the design review is too frequent but nothing major — next: No predictions — end of chain · ↻ start over

Pick "functionality": hey does anyone know how to fix the build | i think the team retrospective raised some of bugs first search functionality — next: needs · ↻ start over

Pick "fine": hey does anyone know how to fix the build | i think the design review is too frequent but biweekly works fine — next: with · ↻ start over

Pick "needs": hey does anyone know how to fix the build | i think the team retrospective raised some of bugs first search functionality needs — next: improvement · to · ↻ start over

Pick "improvement": hey does anyone know how to fix the build | i think the team retrospective raised some of bugs first search functionality needs improvement — next: No predictions — end of chain · ↻ start over

We talked about this as if it were a "Me-bot". We knew it was recommending words based on our individual usage patterns, and we could see our voices in our personalized recommendations.

At the time, we were happy to dismiss it as tech magic. I don't think we realized how simple the algorithm might be.

Keep reading if you want to build one with me :)

#### "Training" Your Model

Let's train on a handful of messages. All we need to do is tally the connections between words. Let's do this one message at a time.

1.

"i think we should probably ship it"

2.

"i think that sounds good"

3.

"i think we should probably wait"

4.

"we should check with the team"

5.

"that sounds good to me"

- + Add message 1

The Transition Matrix

Add messages above to start building the matrix.

*(interactive: all states captured from the page)*

#### Training — after + Add message 1 (The Transition Matrix)

| → | i | think | we | should | probably | ship | it |
|---|---|---|---|---|---|---|---|
| i |  | 1 |  |  |  |  |  |
| think |  |  | 1 |  |  |  |  |
| we |  |  |  | 1 |  |  |  |
| should |  |  |  |  | 1 |  |  |
| probably |  |  |  |  |  | 1 |  |
| ship |  |  |  |  |  |  | 1 |
| it |  |  |  |  |  |  |  |

#### Training — after + Add message 2 (The Transition Matrix)

| → | i | think | we | that | should | probably | ship | it | sounds | good |
|---|---|---|---|---|---|---|---|---|---|---|
| i |  | 2 |  |  |  |  |  |  |  |  |
| think |  |  | 1 | 1 |  |  |  |  |  |  |
| we |  |  |  |  | 1 |  |  |  |  |  |
| that |  |  |  |  |  |  |  |  | 1 |  |
| should |  |  |  |  |  | 1 |  |  |  |  |
| probably |  |  |  |  |  |  | 1 |  |  |  |
| ship |  |  |  |  |  |  |  | 1 |  |  |
| it |  |  |  |  |  |  |  |  |  |  |
| sounds |  |  |  |  |  |  |  |  |  | 1 |
| good |  |  |  |  |  |  |  |  |  |  |

#### Training — after + Add message 3 (The Transition Matrix)

| → | i | think | we | that | should | probably | ship | wait | it | sounds | good |
|---|---|---|---|---|---|---|---|---|---|---|---|
| i |  | 3 |  |  |  |  |  |  |  |  |  |
| think |  |  | 2 | 1 |  |  |  |  |  |  |  |
| we |  |  |  |  | 2 |  |  |  |  |  |  |
| that |  |  |  |  |  |  |  |  |  | 1 |  |
| should |  |  |  |  |  | 2 |  |  |  |  |  |
| probably |  |  |  |  |  |  | 1 | 1 |  |  |  |
| ship |  |  |  |  |  |  |  |  | 1 |  |  |
| wait |  |  |  |  |  |  |  |  |  |  |  |
| it |  |  |  |  |  |  |  |  |  |  |  |
| sounds |  |  |  |  |  |  |  |  |  |  | 1 |
| good |  |  |  |  |  |  |  |  |  |  |  |

#### Training — after + Add message 4 (The Transition Matrix)

| → | i | think | we | that | should | probably | check | ship | wait | it | sounds | good | with | the | team |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i |  | 3 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| think |  |  | 2 | 1 |  |  |  |  |  |  |  |  |  |  |  |
| we |  |  |  |  | 3 |  |  |  |  |  |  |  |  |  |  |
| that |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |
| should |  |  |  |  |  | 2 | 1 |  |  |  |  |  |  |  |  |
| probably |  |  |  |  |  |  |  | 1 | 1 |  |  |  |  |  |  |
| check |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |
| ship |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |  |
| wait |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| it |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sounds |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  |
| good |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| with |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
| the |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| team |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

#### Training — after + Add message 5 (The Transition Matrix)

| → | i | think | we | that | should | probably | check | ship | wait | it | sounds | good | with | the | team | to | me |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i |  | 3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| think |  |  | 2 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| we |  |  |  |  | 3 |  |  |  |  |  |  |  |  |  |  |  |  |
| that |  |  |  |  |  |  |  |  |  |  | 2 |  |  |  |  |  |  |
| should |  |  |  |  |  | 2 | 1 |  |  |  |  |  |  |  |  |  |  |
| probably |  |  |  |  |  |  |  | 1 | 1 |  |  |  |  |  |  |  |  |
| check |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |
| ship |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |
| wait |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| it |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sounds |  |  |  |  |  |  |  |  |  |  |  | 2 |  |  |  |  |  |
| good |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
| with |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  |
| the |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |
| team |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| to |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| me |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

#### Training — after all five messages

All messages added

This finished map of connections between words is called a **frequency table** . Normalize each row and you get a probability distribution of what comes next.

The act of picking a next word based on what you have so far is called **sampling** . We use that same term for this process with modern language models like Claude.

#### Do Some Sampling

Using the same matrix based on 5 texts, go ahead and have a more informed play at our game. We'll show you the probabilities.

i

_

think

100%

The highlighted row is your current context. Pick a word from the available choices to continue.

*(interactive: all states captured from the page)*

#### Do Some Sampling — every context in the 5-message matrix

i _ → think 100%

i think _ → we 67% · that 33% · ↻ start over

i think we _ → should 100%

i think we should _ → probably 67% · check 33%

i think we should probably _ → ship 50% · wait 50%

i think we should probably ship _ → it 100%

i think we should probably ship it _ → End of chain — no more predictions available.

i think we should probably wait _ → End of chain — no more predictions available.

i think we should check _ → with 100%

i think we should check with _ → the 100%

i think we should check with the _ → team 100%

i think we should check with the team _ → End of chain — no more predictions available.

i think that _ → sounds 100%

i think that sounds _ → good 100%

i think that sounds good _ → to 100%

i think that sounds good to _ → me 100%

i think that sounds good to me _ → End of chain — no more predictions available.

#### Scale it up

Five messages gave us a tiny matrix and a handful of predictions. What happens with more data?

- + 1 message

- + 10

- + 50

All 169

5

messages

17

unique words

13

contexts

24

transitions

2

max options

After "probably""should""think":

50%

50%

*(interactive: all states captured from the page)*

#### Scale it up — initial state (5 messages)

After "probably": ship 50% · wait 50%

After "should": probably 67% · check 33%

After "think": we 67% · that 33%

#### Scale it up — after + 1 message

6 messages · 25 unique words · 20 contexts · 36 transitions · 3 max options

After "probably": ship 50% · wait 50%

After "should": probably 67% · check 33%

After "think": we 75% · that 25%

After "to": me 50% · be 50%

After "we": should 60% · need 20% · present 20%

#### Scale it up — after + 10

16 messages · 88 unique words · 73 contexts · 112 transitions · 7 max options

After "a": dentist 50% · recurring 50%

After "be": more 33% · out 33% · in 33%

After "for": a 50% · this 50%

After "i": think 71% · am 14% · just 14%

After "is": showing 33% · too 33% · broken 33%

After "probably": ship 33% · wait 33% · set 33%

After "should": probably 60% · check 20% · be 20%

After "that": sounds 67% · explains 33%

After "the": team 14% · dashboard 14% · design 14% · shared 14% · documentation 14% · new 14% · build 14%

After "think": we 60% · that 20% · weekly 20%

After "to": be 67% · me 33%

After "we": should 57% · need 14% · present 14% · never 14%

#### Scale it up — after + 50

66 messages · 267 unique words · 218 contexts · 421 transitions · 35 max options

After "a": dentist 17% · recurring 17% · security 17% · memory 17% · year 17% · few 17%

After "about": how 50% · a 50%

After "add": more 33% · caching 33% · log 33%

After "am": going 67% · struggling 33%

After "and": it 33% · slow 33% · filter 33%

After "anyone": know 25% · tried 25% · used 25% · have 25%

After "be": more 20% · out 20% · in 20% · an 20% · improved 20%

After "before": end 50% · shipping 50%

After "but": biweekly 50% · nothing 50%

After "can": someone 50% · you 50%

After "check": with 50% · the 50%

After "critical": bugs 33% · is 33% · we 33%

After "does": anyone 67% · this 33%

After "error": message 50% · handling 50%

After "for": the 43% · a 14% · this 14% · new 14% · about 14%

After "good": to 50% · point 50%

After "have": experience 50% · been 50%

After "how": we 50% · critical 50%

After "i": think 57% · am 14% · just 10% · need 5% · will 5% · tried 5% · have 5%

After "in": the 50% · production 50%

*(editor: the page's context-word picker lists only these 20 context words, alphabetically "a" to "in", out of the 218 contexts; the other contexts cannot be chosen on the page)*

#### Scale it up — after All 169 (context word picker)

169 messages · 530 unique words · 426 contexts · 1013 transitions · 88 max options

After "a": dentist 5% · recurring 5% · security 5% · memory 5% · year 5% · few 5% · lot 5% · depth 5%

After "about": how 50% · a 50%

After "add": more 17% · caching 17% · log 17% · integration 17% · aria 17% · request 17%

After "agree": the 50% · we 50%

After "agreed": especially 50% · they 50%

After "am": going 50% · struggling 25% · free 25%

After "an": off 50% · adr 50%

After "and": it 20% · slow 20% · filter 20% · integration 20% · restart 20%

After "anyone": have 33% · know 17% · tried 17% · used 17% · want 17%

After "api": response 50% · is 50%

After "are": not 17% · invited 17% · blocking 17% · flying 17% · in 17% · down 17%

After "at": midnight 50% · trunk 50%

After "b": test 50% · performed 50%

After "be": a 20% · more 10% · out 10% · in 10% · an 10% · improved 10% · overkill 10% · constructive 10%

After "been": using 50% · saying 50%

After "before": end 25% · shipping 25% · making 25% · promoting 25%

After "better": error 33% · branching 33% · monitoring 33%

After "but": biweekly 50% · nothing 50%

After "by": one 50% · environment 50%

After "call": i 50% · schedule 50%

*(editor: the page's context-word picker lists only these 20 context words, alphabetically "a" to "call", out of the 426 contexts; the other 406 contexts cannot be chosen on the page, so they are not shown here)*

#### Scale it up — every reachable size (5 to 169 messages)

*(editor: inventory. controls × values = 3,110 states; captured: 3,110 of 3,110, read from the live page by script. The four buttons only change the number of messages: + 1 message adds 1, + 10 adds 10, + 50 adds 50 and All 169 jumps to 169, each capped at 169, and at 169 all four are disabled. So the buttons reach 165 sizes, every whole number from 5 to 169, and the panel depends only on that number: the same size reached by + 1 message steps, by + 10 steps (5, 15, … 165, 169), by + 50 steps (5, 55, 105, 155, 169), by All 169 and by a mixed path (55, 65, 66, 116, 126, 127, 128, 138, 148, 158, 169) showed identical counters and distributions. The context-word picker multiplies each size by the 3 to 20 words it lists, which gives the 3,110 states. The first table gives the five counters for every size, the second the picker's word list for every size, the third every distribution shown, with the sizes it holds for.)*

| messages | unique words | contexts | transitions | max options |
|---|---|---|---|---|
| 5 | 17 | 13 | 24 | 2 |
| 6 | 25 | 20 | 36 | 3 |
| 7 | 31 | 25 | 42 | 3 |
| 8 | 41 | 34 | 51 | 3 |
| 9 | 49 | 41 | 61 | 3 |
| 10 | 56 | 47 | 68 | 3 |
| 11 | 62 | 52 | 76 | 4 |
| 12 | 67 | 56 | 83 | 5 |
| 13 | 74 | 62 | 91 | 6 |
| 14 | 79 | 66 | 100 | 6 |
| 15 | 85 | 71 | 108 | 6 |
| 16 | 88 | 73 | 112 | 7 |
| 17 | 94 | 78 | 120 | 8 |
| 18 | 98 | 81 | 126 | 8 |
| 19 | 101 | 84 | 131 | 9 |
| 20 | 105 | 88 | 137 | 9 |
| 21 | 110 | 92 | 143 | 10 |
| 22 | 114 | 95 | 149 | 11 |
| 23 | 118 | 98 | 156 | 12 |
| 24 | 122 | 101 | 165 | 14 |
| 25 | 126 | 104 | 170 | 15 |
| 26 | 130 | 107 | 176 | 16 |
| 27 | 132 | 109 | 183 | 17 |
| 28 | 135 | 111 | 189 | 17 |
| 29 | 139 | 114 | 194 | 18 |
| 30 | 143 | 117 | 199 | 19 |
| 31 | 146 | 119 | 204 | 20 |
| 32 | 149 | 121 | 210 | 20 |
| 33 | 153 | 124 | 214 | 20 |
| 34 | 158 | 128 | 221 | 21 |
| 35 | 163 | 133 | 229 | 22 |
| 36 | 165 | 135 | 234 | 22 |
| 37 | 170 | 140 | 243 | 22 |
| 38 | 173 | 143 | 249 | 23 |
| 39 | 177 | 146 | 257 | 24 |
| 40 | 180 | 148 | 262 | 24 |
| 41 | 180 | 148 | 265 | 24 |
| 42 | 182 | 150 | 271 | 24 |
| 43 | 186 | 153 | 276 | 25 |
| 44 | 189 | 156 | 281 | 26 |
| 45 | 194 | 160 | 288 | 26 |
| 46 | 196 | 161 | 294 | 26 |
| 47 | 201 | 165 | 299 | 27 |
| 48 | 203 | 167 | 304 | 27 |
| 49 | 206 | 170 | 312 | 27 |
| 50 | 210 | 173 | 316 | 28 |
| 51 | 214 | 176 | 324 | 29 |
| 52 | 218 | 179 | 331 | 30 |
| 53 | 222 | 182 | 335 | 30 |
| 54 | 226 | 185 | 342 | 31 |
| 55 | 230 | 188 | 349 | 31 |
| 56 | 234 | 191 | 356 | 32 |
| 57 | 238 | 195 | 365 | 32 |
| 58 | 239 | 196 | 371 | 32 |
| 59 | 245 | 202 | 379 | 33 |
| 60 | 247 | 204 | 385 | 34 |
| 61 | 251 | 207 | 392 | 34 |
| 62 | 254 | 209 | 397 | 34 |
| 63 | 257 | 211 | 405 | 34 |
| 64 | 260 | 213 | 409 | 35 |
| 65 | 265 | 217 | 416 | 35 |
| 66 | 267 | 218 | 421 | 35 |
| 67 | 271 | 222 | 429 | 36 |
| 68 | 275 | 226 | 434 | 37 |
| 69 | 280 | 230 | 441 | 38 |
| 70 | 282 | 232 | 447 | 38 |
| 71 | 286 | 236 | 454 | 38 |
| 72 | 290 | 239 | 459 | 39 |
| 73 | 292 | 240 | 464 | 39 |
| 74 | 295 | 242 | 472 | 41 |
| 75 | 297 | 244 | 477 | 42 |
| 76 | 298 | 245 | 483 | 42 |
| 77 | 301 | 247 | 489 | 42 |
| 78 | 304 | 249 | 496 | 42 |
| 79 | 306 | 250 | 502 | 42 |
| 80 | 310 | 253 | 508 | 43 |
| 81 | 314 | 257 | 516 | 44 |
| 82 | 317 | 259 | 521 | 44 |
| 83 | 320 | 261 | 526 | 44 |
| 84 | 322 | 262 | 532 | 45 |
| 85 | 323 | 263 | 536 | 45 |
| 86 | 325 | 265 | 543 | 46 |
| 87 | 326 | 265 | 546 | 46 |
| 88 | 330 | 268 | 552 | 47 |
| 89 | 332 | 269 | 557 | 47 |
| 90 | 334 | 271 | 562 | 48 |
| 91 | 337 | 273 | 567 | 48 |
| 92 | 341 | 276 | 574 | 50 |
| 93 | 344 | 278 | 580 | 50 |
| 94 | 347 | 281 | 587 | 50 |
| 95 | 349 | 282 | 591 | 50 |
| 96 | 352 | 284 | 598 | 52 |
| 97 | 353 | 285 | 604 | 52 |
| 98 | 353 | 286 | 610 | 52 |
| 99 | 359 | 292 | 617 | 52 |
| 100 | 361 | 293 | 622 | 52 |
| 101 | 364 | 296 | 630 | 52 |
| 102 | 367 | 298 | 636 | 53 |
| 103 | 370 | 300 | 641 | 53 |
| 104 | 373 | 302 | 647 | 54 |
| 105 | 376 | 304 | 653 | 54 |
| 106 | 378 | 306 | 659 | 54 |
| 107 | 381 | 308 | 665 | 54 |
| 108 | 386 | 312 | 672 | 55 |
| 109 | 389 | 314 | 677 | 55 |
| 110 | 392 | 317 | 684 | 56 |
| 111 | 393 | 318 | 689 | 56 |
| 112 | 395 | 320 | 695 | 57 |
| 113 | 398 | 322 | 700 | 57 |
| 114 | 400 | 323 | 706 | 58 |
| 115 | 403 | 325 | 713 | 58 |
| 116 | 407 | 328 | 719 | 59 |
| 117 | 408 | 328 | 724 | 59 |
| 118 | 410 | 329 | 731 | 59 |
| 119 | 414 | 332 | 737 | 59 |
| 120 | 417 | 335 | 742 | 60 |
| 121 | 418 | 336 | 747 | 60 |
| 122 | 419 | 337 | 752 | 61 |
| 123 | 421 | 339 | 758 | 62 |
| 124 | 424 | 342 | 762 | 63 |
| 125 | 426 | 343 | 768 | 64 |
| 126 | 428 | 344 | 773 | 65 |
| 127 | 430 | 346 | 776 | 65 |
| 128 | 434 | 349 | 781 | 66 |
| 129 | 435 | 350 | 786 | 66 |
| 130 | 436 | 352 | 794 | 68 |
| 131 | 438 | 354 | 798 | 68 |
| 132 | 441 | 356 | 802 | 69 |
| 133 | 443 | 358 | 809 | 69 |
| 134 | 444 | 359 | 815 | 69 |
| 135 | 447 | 361 | 820 | 70 |
| 136 | 450 | 363 | 826 | 70 |
| 137 | 452 | 365 | 833 | 71 |
| 138 | 454 | 366 | 840 | 71 |
| 139 | 455 | 368 | 846 | 71 |
| 140 | 458 | 370 | 851 | 71 |
| 141 | 460 | 371 | 857 | 71 |
| 142 | 461 | 373 | 863 | 72 |
| 143 | 464 | 376 | 867 | 72 |
| 144 | 464 | 376 | 873 | 72 |
| 145 | 466 | 378 | 880 | 73 |
| 146 | 470 | 381 | 886 | 74 |
| 147 | 473 | 383 | 893 | 75 |
| 148 | 476 | 385 | 900 | 77 |
| 149 | 479 | 387 | 905 | 78 |
| 150 | 482 | 389 | 910 | 79 |
| 151 | 485 | 391 | 914 | 79 |
| 152 | 489 | 394 | 918 | 80 |
| 153 | 491 | 396 | 925 | 81 |
| 154 | 493 | 397 | 929 | 81 |
| 155 | 498 | 401 | 937 | 82 |
| 156 | 499 | 402 | 942 | 83 |
| 157 | 502 | 405 | 947 | 83 |
| 158 | 503 | 406 | 951 | 84 |
| 159 | 504 | 406 | 955 | 84 |
| 160 | 508 | 409 | 961 | 85 |
| 161 | 511 | 411 | 965 | 86 |
| 162 | 511 | 411 | 970 | 86 |
| 163 | 513 | 413 | 977 | 86 |
| 164 | 516 | 415 | 982 | 87 |
| 165 | 518 | 416 | 988 | 87 |
| 166 | 519 | 416 | 993 | 87 |
| 167 | 523 | 419 | 998 | 87 |
| 168 | 526 | 423 | 1006 | 88 |
| 169 | 530 | 426 | 1013 | 88 |

*(editor: the picker lists only context words that have two or more next words, in alphabetical order, and never more than 20 of them; contexts beyond the twentieth cannot be chosen on the page.)*

| messages | context words in the picker |
|---|---|
| 5 | probably · should · think |
| 6 | probably · should · think · to · we |
| 7 to 8 | probably · should · the · think · to · we |
| 9 to 12 | be · i · probably · should · the · think · to · we |
| 13 | be · i · probably · should · that · the · think · to · we |
| 14 | a · be · for · i · probably · should · that · the · think · to · we |
| 15 to 17 | a · be · for · i · is · probably · should · that · the · think · to · we |
| 18 to 19 | a · anyone · be · for · i · is · new · probably · should · that · the · think · to · we |
| 20 | a · anyone · be · for · i · is · need · new · probably · should · that · the · think · to · we |
| 21 | a · anyone · be · can · for · i · is · need · new · probably · should · that · the · think · to · we |
| 22 to 26 | a · anyone · be · can · for · i · is · need · new · probably · should · that · the · think · to · up · we |
| 27 | a · anyone · be · can · for · i · is · need · new · probably · should · that · the · think · to · under · up · we |
| 28 to 29 | a · anyone · be · before · can · for · i · is · more · need · new · probably · should · that · the · think · to · under · up · we |
| 30 | a · anyone · be · before · can · for · i · is · meeting · more · need · new · probably · should · that · the · think · to · under · up |
| 31 | a · anyone · be · before · can · for · i · is · meeting · more · need · new · probably · should · that · the · they · think · to · under |
| 32 | a · am · anyone · be · before · can · for · i · is · meeting · more · need · new · probably · should · that · the · they · think · this |
| 33 | a · am · anyone · be · before · can · for · i · is · meeting · more · need · new · of · probably · should · that · the · they · think |
| 34 to 35 | a · am · anyone · be · before · can · for · i · in · is · meeting · more · need · new · of · probably · should · that · the · they |
| 36 | a · am · anyone · be · before · can · does · for · i · in · is · meeting · more · need · new · of · probably · should · that · the |
| 37 to 38 | a · am · anyone · be · before · can · does · for · i · in · is · meeting · more · need · new · of · off · probably · should · that |
| 39 | a · add · am · anyone · be · before · can · does · for · i · in · is · meeting · more · need · new · of · off · probably · should |
| 40 | a · add · am · anyone · be · before · can · does · for · i · in · is · just · meeting · more · need · new · of · off · probably |
| 41 | a · add · am · anyone · be · before · can · critical · does · for · how · i · in · is · just · meeting · more · need · new · of |
| 42 to 45 | a · add · am · anyone · be · before · can · critical · does · for · how · i · in · is · it · just · meeting · more · need · new |
| 46 to 48 | a · add · am · anyone · be · before · can · critical · does · error · for · how · i · in · is · it · just · meeting · more · need |
| 49 to 50 | a · add · am · anyone · be · before · can · critical · does · error · for · how · i · in · is · it · just · last · meeting · more |
| 51 to 54 | a · add · am · anyone · be · before · can · check · critical · does · error · for · how · i · in · is · it · just · last · meeting |
| 55 to 56 | a · add · am · anyone · be · before · can · check · critical · does · error · for · good · how · i · in · is · it · just · last |
| 57 to 62 | a · add · am · and · anyone · be · before · can · check · critical · does · error · for · good · how · i · in · is · it · just |
| 63 to 64 | a · about · add · am · and · anyone · be · before · can · check · critical · does · error · for · good · have · how · i · in · is |
| 65 to 75 | a · about · add · am · and · anyone · be · before · but · can · check · critical · does · error · for · good · have · how · i · in |
| 76 to 90 | a · about · add · am · and · anyone · be · before · but · can · check · critical · design · does · error · for · good · have · how · i |
| 91 to 99 | a · about · add · am · an · and · anyone · be · before · but · can · check · critical · design · does · error · for · good · have · how |
| 100 | a · about · add · am · an · and · anyone · be · before · but · can · check · critical · design · does · error · feature · for · good · have |
| 101 to 107 | a · about · add · am · an · and · anyone · be · before · but · can · check · critical · design · do · does · error · feature · for · good |
| 108 to 110 | a · about · add · am · an · and · anyone · api · be · before · but · can · check · critical · design · do · does · error · feature · for |
| 111 to 112 | a · about · add · am · an · and · anyone · api · be · before · but · can · check · critical · database · design · do · does · error · feature |
| 113 | a · about · add · am · an · and · anyone · api · are · be · before · but · can · check · critical · database · design · do · does · error |
| 114 | a · about · add · am · an · and · anyone · api · are · be · before · but · call · can · check · critical · database · design · do · does |
| 115 to 116 | a · about · add · am · an · and · anyone · api · are · be · before · but · call · can · check · critical · current · database · design · do |
| 117 | a · about · add · am · an · and · anyone · api · are · be · before · but · by · call · can · check · critical · current · database · design |
| 118 | a · about · add · am · an · and · anyone · api · are · be · before · better · but · by · call · can · check · critical · current · database |
| 119 to 122 | a · about · add · am · an · and · anyone · api · are · at · be · before · better · but · by · call · can · check · critical · current |
| 123 to 132 | a · about · add · agreed · am · an · and · anyone · api · are · at · be · before · better · but · by · call · can · check · critical |
| 133 to 140 | a · about · add · agree · agreed · am · an · and · anyone · api · are · at · be · before · better · but · by · call · can · check |
| 141 to 142 | a · about · add · agree · agreed · am · an · and · anyone · api · are · at · be · been · before · better · but · by · call · can |
| 143 to 169 | a · about · add · agree · agreed · am · an · and · anyone · api · are · at · b · be · been · before · better · but · by · call |

*(editor: each row is the distribution the page shows after choosing that context word, for the sizes in the second column; a row shows at most eight next words, so the percentages of a longer row do not add up to 100%.)*

| After | messages | distribution shown |
|---|---|---|
| "a" | 14 to 39 | dentist 50% · recurring 50% |
| "a" | 40 to 50 | dentist 33% · recurring 33% · security 33% |
| "a" | 51 to 62 | dentist 25% · recurring 25% · security 25% · memory 25% |
| "a" | 63 to 64 | dentist 20% · recurring 20% · security 20% · memory 20% · year 20% |
| "a" | 65 to 66 | dentist 17% · recurring 17% · security 17% · memory 17% · year 17% · few 17% |
| "a" | 67 to 70 | dentist 14% · recurring 14% · security 14% · memory 14% · year 14% · few 14% · lot 14% |
| "a" | 71 to 72 | dentist 13% · recurring 13% · security 13% · memory 13% · year 13% · few 13% · lot 13% · depth 13% |
| "a" | 73 to 77 | dentist 11% · recurring 11% · security 11% · memory 11% · year 11% · few 11% · lot 11% · depth 11% |
| "a" | 78 to 80 | dentist 10% · recurring 10% · security 10% · memory 10% · year 10% · few 10% · lot 10% · depth 10% |
| "a" | 81 to 96 | dentist 9% · recurring 9% · security 9% · memory 9% · year 9% · few 9% · lot 9% · depth 9% |
| "a" | 97 to 102 | dentist 8% · recurring 8% · security 8% · memory 8% · year 8% · few 8% · lot 8% · depth 8% |
| "a" | 103 to 117 | dentist 7% · recurring 7% · security 7% · memory 7% · year 7% · few 7% · lot 7% · depth 7% |
| "a" | 118 to 164 | dentist 6% · recurring 6% · security 6% · memory 6% · year 6% · few 6% · lot 6% · depth 6% |
| "a" | 165 to 169 | dentist 5% · recurring 5% · security 5% · memory 5% · year 5% · few 5% · lot 5% · depth 5% |
| "about" | 63 to 169 | how 50% · a 50% |
| "add" | 39 to 60 | more 50% · caching 50% |
| "add" | 61 to 97 | more 33% · caching 33% · log 33% |
| "add" | 98 to 106 | more 25% · caching 25% · log 25% · integration 25% |
| "add" | 107 to 165 | more 20% · caching 20% · log 20% · integration 20% · aria 20% |
| "add" | 166 to 169 | more 17% · caching 17% · log 17% · integration 17% · aria 17% · request 17% |
| "agree" | 133 to 169 | the 50% · we 50% |
| "agreed" | 123 to 169 | especially 50% · they 50% |
| "am" | 32 to 57 | going 50% · struggling 50% |
| "am" | 58 to 94 | going 67% · struggling 33% |
| "am" | 95 to 169 | going 50% · struggling 25% · free 25% |
| "an" | 91 to 169 | off 50% · adr 50% |
| "and" | 57 to 60 | it 50% · slow 50% |
| "and" | 61 to 85 | it 33% · slow 33% · filter 33% |
| "and" | 86 to 152 | it 25% · slow 25% · filter 25% · integration 25% |
| "and" | 153 to 169 | it 20% · slow 20% · filter 20% · integration 20% · restart 20% |
| "anyone" | 18 to 47 | know 50% · tried 50% |
| "anyone" | 48 to 61 | know 33% · tried 33% · used 33% |
| "anyone" | 62 to 93 | know 25% · tried 25% · used 25% · have 25% |
| "anyone" | 94 to 129 | know 20% · tried 20% · used 20% · have 20% · want 20% |
| "anyone" | 130 to 169 | have 33% · know 17% · tried 17% · used 17% · want 17% |
| "api" | 108 to 169 | response 50% · is 50% |
| "are" | 113 to 122 | not 50% · invited 50% |
| "are" | 123 to 132 | not 33% · invited 33% · blocking 33% |
| "are" | 133 to 141 | not 25% · invited 25% · blocking 25% · flying 25% |
| "are" | 142 to 154 | not 20% · invited 20% · blocking 20% · flying 20% · in 20% |
| "are" | 155 to 169 | not 17% · invited 17% · blocking 17% · flying 17% · in 17% · down 17% |
| "at" | 119 to 169 | midnight 50% · trunk 50% |
| "b" | 143 to 169 | test 50% · performed 50% |
| "be" | 9 to 10 | more 50% · out 50% |
| "be" | 11 to 36 | more 33% · out 33% · in 33% |
| "be" | 37 to 51 | more 25% · out 25% · in 25% · an 25% |
| "be" | 52 to 78 | more 20% · out 20% · in 20% · an 20% · improved 20% |
| "be" | 79 to 88 | more 17% · out 17% · in 17% · an 17% · improved 17% · overkill 17% |
| "be" | 89 to 96 | more 14% · out 14% · in 14% · an 14% · improved 14% · overkill 14% · constructive 14% |
| "be" | 97 to 103 | more 13% · out 13% · in 13% · an 13% · improved 13% · overkill 13% · constructive 13% · a 13% |
| "be" | 104 to 120 | more 11% · out 11% · in 11% · an 11% · improved 11% · overkill 11% · constructive 11% · a 11% |
| "be" | 121 to 169 | a 20% · more 10% · out 10% · in 10% · an 10% · improved 10% · overkill 10% · constructive 10% |
| "been" | 141 to 169 | using 50% · saying 50% |
| "before" | 28 to 92 | end 50% · shipping 50% |
| "before" | 93 to 100 | end 33% · shipping 33% · making 33% |
| "before" | 101 to 169 | end 25% · shipping 25% · making 25% · promoting 25% |
| "better" | 118 to 161 | error 50% · branching 50% |
| "better" | 162 to 169 | error 33% · branching 33% · monitoring 33% |
| "but" | 65 to 169 | biweekly 50% · nothing 50% |
| "by" | 117 to 169 | one 50% · environment 50% |
| "call" | 114 to 169 | i 50% · schedule 50% |
| "can" | 21 to 69 | someone 50% · you 50% |
| "can" | 70 to 104 | someone 67% · you 33% |
| "can" | 105 to 142 | someone 50% · you 25% · draft 25% |
| "check" | 51 to 74 | with 50% · the 50% |
| "check" | 75 to 100 | the 67% · with 33% |
| "check" | 101 to 130 | the 50% · with 25% · before 25% |
| "check" | 131 to 140 | the 60% · with 20% · before 20% |
| "critical" | 41 | bugs 50% · is 50% |
| "critical" | 42 to 132 | bugs 33% · is 33% · we 33% |
| "current" | 115 to 122 | approach 50% · rotation 50% |
| "database" | 111 to 118 | query 50% · migration 50% |
| "design" | 76 to 96 | files 50% · review 50% |
| "design" | 97 to 117 | files 33% · review 33% · problem 33% |
| "do" | 101 to 116 | some 50% · a 50% |
| "does" | 36 to 61 | anyone 50% · this 50% |
| "does" | 62 to 93 | anyone 67% · this 33% |
| "does" | 94 to 114 | anyone 75% · this 25% |
| "error" | 46 to 113 | message 50% · handling 50% |
| "feature" | 100 to 112 | flag 50% · looks 50% |
| "for" | 14 to 25 | a 50% · this 50% |
| "for" | 26 to 28 | a 33% · this 33% · the 33% |
| "for" | 29 to 38 | the 50% · a 25% · this 25% |
| "for" | 39 to 53 | the 60% · a 20% · this 20% |
| "for" | 54 to 62 | the 50% · a 17% · this 17% · new 17% |
| "for" | 63 to 75 | the 43% · a 14% · this 14% · new 14% · about 14% |
| "for" | 76 to 78 | the 38% · a 13% · this 13% · new 13% · about 13% · tomorrow 13% |
| "for" | 79 to 85 | the 33% · this 22% · a 11% · new 11% · about 11% · tomorrow 11% |
| "for" | 86 to 110 | the 30% · this 20% · a 10% · new 10% · about 10% · tomorrow 10% · testing 10% |
| "good" | 55 to 99 | to 50% · point 50% |
| "good" | 100 to 106 | to 33% · point 33% · in 33% |
| "good" | 107 | to 25% · point 25% · in 25% · call 25% |
| "have" | 63 to 76 | experience 50% · been 50% |
| "have" | 77 to 82 | experience 33% · been 33% · your 33% |
| "have" | 83 to 100 | experience 25% · been 25% · your 25% · known 25% |
| "how" | 41 to 69 | we 50% · critical 50% |
| "how" | 70 to 99 | we 33% · critical 33% · this 33% |
| "i" | 9 to 11 | think 80% · am 20% |
| "i" | 12 to 14 | think 67% · am 17% · just 17% |
| "i" | 15 to 16 | think 71% · am 14% · just 14% |
| "i" | 17 to 19 | think 75% · am 13% · just 13% |
| "i" | 20 to 23 | think 67% · am 11% · just 11% · need 11% |
| "i" | 24 to 26 | think 70% · am 10% · just 10% · need 10% |
| "i" | 27 to 31 | think 73% · am 9% · just 9% · need 9% |
| "i" | 32 to 36 | think 67% · am 17% · just 8% · need 8% |
| "i" | 37 to 39 | think 69% · am 15% · just 8% · need 8% |
| "i" | 40 to 42 | think 64% · am 14% · just 14% · need 7% |
| "i" | 43 to 45 | think 60% · am 13% · just 13% · need 7% · will 7% |
| "i" | 46 to 48 | think 63% · am 13% · just 13% · need 6% · will 6% |
| "i" | 49 to 51 | think 59% · am 12% · just 12% · need 6% · will 6% · tried 6% |
| "i" | 52 to 57 | think 61% · am 11% · just 11% · need 6% · will 6% · tried 6% |
| "i" | 58 to 62 | think 58% · am 16% · just 11% · need 5% · will 5% · tried 5% |
| "i" | 63 to 65 | think 55% · am 15% · just 10% · need 5% · will 5% · tried 5% · have 5% |
| "i" | 66 to 73 | think 57% · am 14% · just 10% · need 5% · will 5% · tried 5% · have 5% |
| "i" | 74 to 77 | think 59% · am 14% · just 9% · need 5% · will 5% · tried 5% · have 5% |
| "i" | 78 to 83 | think 61% · am 13% · just 9% · need 4% · will 4% · tried 4% · have 4% |
| "i" | 84 to 88 | think 63% · am 13% · just 8% · need 4% · will 4% · tried 4% · have 4% |
| "i" | 89 to 90 | think 60% · am 12% · just 8% · tried 8% · need 4% · will 4% · have 4% |
| "in" | 34 to 59 | the 67% · production 33% |
| "in" | 60 to 75 | the 50% · production 50% |
| "is" | 15 | showing 50% · too 50% |
| "is" | 16 to 18 | showing 33% · too 33% · broken 33% |
| "is" | 19 to 23 | showing 25% · too 25% · broken 25% · surprisingly 25% |
| "is" | 24 to 25 | showing 20% · too 20% · broken 20% · surprisingly 20% · in 20% |
| "is" | 26 to 33 | showing 17% · too 17% · broken 17% · surprisingly 17% · in 17% · responsible 17% |
| "is" | 34 to 37 | showing 14% · too 14% · broken 14% · surprisingly 14% · in 14% · responsible 14% · still 14% |
| "is" | 38 to 40 | too 25% · showing 13% · broken 13% · surprisingly 13% · in 13% · responsible 13% · still 13% |
| "is" | 41 to 43 | too 22% · showing 11% · broken 11% · surprisingly 11% · in 11% · responsible 11% · still 11% · it 11% |
| "is" | 44 to 53 | too 20% · showing 10% · broken 10% · surprisingly 10% · in 10% · responsible 10% · still 10% · it 10% |
| "is" | 54 to 59 | too 18% · showing 9% · broken 9% · surprisingly 9% · in 9% · responsible 9% · still 9% · it 9% |
| "is" | 60 to 64 | too 25% · showing 8% · broken 8% · surprisingly 8% · in 8% · responsible 8% · still 8% · it 8% |
| "it" | 42 to 48 | off 50% · today 50% |
| "it" | 49 to 56 | off 25% · today 25% · last 25% · worked 25% |
| "it" | 57 to 62 | off 20% · today 20% · last 20% · worked 20% · into 20% |
| "just" | 40 to 62 | realized 50% · found 50% |
| "last" | 49 to 56 | time 50% · quarter 50% |
| "meeting" | 30 to 54 | for 50% · went 50% |
| "more" | 28 to 50 | careful 50% · tests 50% |
| "need" | 20 to 22 | to 50% · help 50% |
| "need" | 23 to 45 | to 67% · help 33% |
| "need" | 46 to 48 | to 50% · help 25% · better 25% |
| "new" | 18 to 45 | hire 50% · cafe 50% |
| "of" | 33 to 41 | day 50% · merging 50% |
| "off" | 37 to 40 | after 50% · by 50% |
| "probably" | 5 to 13 | ship 50% · wait 50% |
| "probably" | 14 to 40 | ship 33% · wait 33% · set 33% |
| "should" | 5 to 10 | probably 67% · check 33% |
| "should" | 11 to 13 | probably 50% · check 25% · be 25% |
| "should" | 14 to 27 | probably 60% · check 20% · be 20% |
| "should" | 28 to 34 | probably 50% · check 17% · be 17% · add 17% |
| "should" | 35 to 38 | probably 43% · check 14% · be 14% · add 14% · turn 14% |
| "should" | 39 | probably 38% · add 25% · check 13% · be 13% · turn 13% |
| "that" | 13 to 24 | sounds 67% · explains 33% |
| "that" | 25 to 26 | sounds 50% · explains 25% · makes 25% |
| "that" | 27 to 38 | sounds 40% · explains 20% · makes 20% · falls 20% |
| "the" | 7 to 9 | team 50% · dashboard 50% |
| "the" | 10 | team 33% · dashboard 33% · design 33% |
| "the" | 11 | team 25% · dashboard 25% · design 25% · shared 25% |
| "the" | 12 | team 20% · dashboard 20% · design 20% · shared 20% · documentation 20% |
| "the" | 13 to 15 | team 17% · dashboard 17% · design 17% · shared 17% · documentation 17% · new 17% |
| "the" | 16 | team 14% · dashboard 14% · design 14% · shared 14% · documentation 14% · new 14% · build 14% |
| "the" | 17 | team 13% · dashboard 13% · design 13% · shared 13% · documentation 13% · new 13% · build 13% · same 13% |
| "the" | 18 | new 22% · team 11% · dashboard 11% · design 11% · shared 11% · documentation 11% · build 11% · same 11% |
| "the" | 19 to 20 | new 20% · team 10% · dashboard 10% · design 10% · shared 10% · documentation 10% · build 10% · same 10% |
| "the" | 21 | new 18% · team 9% · dashboard 9% · design 9% · shared 9% · documentation 9% · build 9% · same 9% |
| "the" | 22 | new 17% · team 8% · dashboard 8% · design 8% · shared 8% · documentation 8% · build 8% · same 8% |
| "the" | 23 | new 15% · team 8% · dashboard 8% · design 8% · shared 8% · documentation 8% · build 8% · same 8% |
| "the" | 24 | new 13% · team 7% · dashboard 7% · design 7% · shared 7% · documentation 7% · build 7% · same 7% |
| "the" | 25 | new 13% · team 6% · dashboard 6% · design 6% · shared 6% · documentation 6% · build 6% · same 6% |
| "the" | 26 | new 12% · team 6% · dashboard 6% · design 6% · shared 6% · documentation 6% · build 6% · same 6% |
| "the" | 27 to 28 | new 11% · team 6% · dashboard 6% · design 6% · shared 6% · documentation 6% · build 6% · same 6% |
| "the" | 29 | new 11% · team 5% · dashboard 5% · design 5% · shared 5% · documentation 5% · build 5% · same 5% |
| "the" | 30 to 33 | new 10% · team 5% · dashboard 5% · design 5% · shared 5% · documentation 5% · build 5% · same 5% |
| "the" | 34 | new 9% · team 5% · dashboard 5% · design 5% · shared 5% · documentation 5% · build 5% · same 5% |
| "the" | 35 to 36 | new 9% · team 4% · dashboard 4% · design 4% · shared 4% · documentation 4% · build 4% · same 4% |
| "they" | 31 to 35 | should 50% · seemed 50% |
| "think" | 5 | we 67% · that 33% |
| "think" | 6 to 14 | we 75% · that 25% |
| "think" | 15 to 16 | we 60% · that 20% · weekly 20% |
| "think" | 17 to 23 | we 50% · that 17% · weekly 17% · its 17% |
| "think" | 24 to 26 | we 43% · that 14% · weekly 14% · its 14% · the 14% |
| "think" | 27 to 33 | we 38% · that 25% · weekly 13% · its 13% · the 13% |
| "this" | 32 | error 50% · merge 50% |
| "to" | 6 to 8 | me 50% · be 50% |
| "to" | 9 to 21 | be 67% · me 33% |
| "to" | 22 | be 50% · me 25% · friday 25% |
| "to" | 23 to 31 | be 40% · me 20% · friday 20% · prioritize 20% |
| "under" | 27 to 31 | projects 50% · the 50% |
| "up" | 22 to 30 | a 50% · to 50% |
| "we" | 6 to 11 | should 60% · need 20% · present 20% |
| "we" | 12 to 13 | should 50% · need 17% · present 17% · never 17% |
| "we" | 14 to 22 | should 57% · need 14% · present 14% · never 14% |
| "we" | 23 to 27 | should 50% · need 25% · present 13% · never 13% |
| "we" | 28 to 29 | should 56% · need 22% · present 11% · never 11% |

#### The knobs

When you were sampling, you could see probabilities, but you also used your instincts about which words "felt right."

If you had to write *code* to make those choices instead of using your gut, **what encoded rule do you think would create the best result?**

Always pick the highest-probability word

Pick semi-randomly, according to probabilities

Pick according to probabilities, but also boost the most likely choices

Ignore anything below a certain probability threshold

Only consider the top N options

Goblin mode — ignore the probabilities and pick something random

Show me the knobs

*(interactive: all states captured from the page)*

#### The knobs — after Show me the knobs

Awesome. Play with the knobs below to see how sampling parameters impact a language model's choices. Then check how your intuitions mapped.

Developers use parameters like temperature and tail trimming to improve sampling after the probabilities are generated.

After "think": we 67% · that 33%

i think

Temperature 1.00 (focused ↔ random)

Sampling faithfully from the distribution.

Tail trimming

Remove unlikely words entirely before sampling.

None · Top-k · Top-p

Generate · reset

If you made a choice earlier, you intuitively selected one of these approaches.

How did my instinct map to these parameters?

#### The knobs — every setting

*(editor: inventory. controls × values = 93,456 states; captured: 93,456 of 93,456, each set on the live page by script and read back. Temperature: 59 values, 0.10 to 3.00 in steps of 0.05. Tail trimming: 99 settings, None, Top-k with Top words 1 to 8, and Top-p with Probability mass 0.10 to 0.99 in steps of 0.01. Context: the 16 words that Generate can reach from "i think". 59 × 99 × 16 = 93,456. The panel always uses the 5-message matrix, whatever size "Scale it up" is set to (checked at 169 messages). The 16 contexts fall into four kinds that behave alike, so the tables below cover every state: two next words at 67% and 33% ("think", "should"), two at 50% each ("probably"), one next word at 100% (nine contexts), and End of chain (four contexts).)*

#### The knobs — Generate and reset

*(editor: each click on Generate samples one next word with the current settings, adds it to the sentence and makes it the new context; at an End of chain context Generate changes nothing; reset returns to "i think". The sampled word is random, so the path differs from run to run; these are all the contexts it can reach, with the panel at Temperature 1.00 and no trimming.)*

| After | Sentence shown | Distribution shown |
|---|---|---|
| "think" | i think | we 67% · that 33% |
| "we" | i think we | should 100% |
| "should" | i think we should | probably 67% · check 33% |
| "probably" | i think we should probably | ship 50% · wait 50% |
| "ship" | i think we should probably ship | it 100% |
| "it" | i think we should probably ship it | End of chain. |
| "wait" | i think we should probably wait | End of chain. |
| "check" | i think we should check | with 100% |
| "with" | i think we should check with | the 100% |
| "the" | i think we should check with the | team 100% |
| "team" | i think we should check with the team | End of chain. |
| "that" | i think that | sounds 100% |
| "sounds" | i think that sounds | good 100% |
| "good" | i think that sounds good | to 100% |
| "to" | i think that sounds good to | me 100% |
| "me" | i think that sounds good to me | End of chain. |

#### Temperature slider — description for every setting (0.10 to 3.00, steps of 0.05)

| Temperature | Description shown |
|---|---|
| 0.10 to 0.45 | Heavily favoring the most likely word — predictable, repetitive. |
| 0.50 to 0.85 | Boosting likely choices — coherent but safe. |
| 0.90 to 1.15 | Sampling faithfully from the distribution. |
| 1.20 to 1.95 | Flattening the distribution — more surprise, less focus. |
| 2.00 to 3.00 | Near-uniform — chaotic, unpredictable output. |

#### Temperature slider — distribution for every setting, tail trimming None

| Temperature | After "think" | After "should" |
|---|---|---|
| 0.10 | we 100% · that 0% | probably 100% · check 0% |
| 0.15 | we 99% · that 1% | probably 99% · check 1% |
| 0.20 | we 97% · that 3% | probably 97% · check 3% |
| 0.25 | we 94% · that 6% | probably 94% · check 6% |
| 0.30 | we 91% · that 9% | probably 91% · check 9% |
| 0.35 | we 88% · that 12% | probably 88% · check 12% |
| 0.40 | we 85% · that 15% | probably 85% · check 15% |
| 0.45 | we 82% · that 18% | probably 82% · check 18% |
| 0.50 | we 80% · that 20% | probably 80% · check 20% |
| 0.55 | we 78% · that 22% | probably 78% · check 22% |
| 0.60 | we 76% · that 24% | probably 76% · check 24% |
| 0.65 | we 74% · that 26% | probably 74% · check 26% |
| 0.70 | we 73% · that 27% | probably 73% · check 27% |
| 0.75 | we 72% · that 28% | probably 72% · check 28% |
| 0.80 | we 70% · that 30% | probably 70% · check 30% |
| 0.85 | we 69% · that 31% | probably 69% · check 31% |
| 0.90 | we 68% · that 32% | probably 68% · check 32% |
| 0.95 to 1.00 | we 67% · that 33% | probably 67% · check 33% |
| 1.05 | we 66% · that 34% | probably 66% · check 34% |
| 1.10 to 1.15 | we 65% · that 35% | probably 65% · check 35% |
| 1.20 to 1.25 | we 64% · that 36% | probably 64% · check 36% |
| 1.30 to 1.35 | we 63% · that 37% | probably 63% · check 37% |
| 1.40 to 1.45 | we 62% · that 38% | probably 62% · check 38% |
| 1.50 to 1.60 | we 61% · that 39% | probably 61% · check 39% |
| 1.65 to 1.80 | we 60% · that 40% | probably 60% · check 40% |
| 1.85 to 2.00 | we 59% · that 41% | probably 59% · check 41% |
| 2.05 to 2.25 | we 58% · that 42% | probably 58% · check 42% |
| 2.30 to 2.65 | we 57% · that 43% | probably 57% · check 43% |
| 2.70 to 3.00 | we 56% · that 44% | probably 56% · check 44% |

*(editor: temperature does not change the other contexts: After "probably" shows ship 50% · wait 50% at every temperature, a context with one next word shows that word at 100%, and an End of chain context shows "End of chain.")*

#### Tail trimming — Top-k

Top words 3

Only the 3 most likely words survive.

#### Tail trimming — Top-p

Probability mass 0.90

Keep the smallest set of words whose probabilities sum to 90%.

Unlike top-k, this adapts to confidence — when the model is sure, fewer words survive. When uncertain, more do.

#### Tail trimming — Top-k, every setting (Top words 1 to 8)

| Top words | Text shown | After "think" | After "should" | After "probably" |
|---|---|---|---|---|
| 1 | Only the 1 most likely words survive. | we 100% · that — at every temperature | probably 100% · check — at every temperature | ship 100% · wait — at every temperature |
| 2 | Only the 2 most likely words survive. | same as with None | same as with None | same as with None |
| 3 | Only the 3 most likely words survive. | same as with None | same as with None | same as with None |
| 4 | Only the 4 most likely words survive. | same as with None | same as with None | same as with None |
| 5 | Only the 5 most likely words survive. | same as with None | same as with None | same as with None |
| 6 | Only the 6 most likely words survive. | same as with None | same as with None | same as with None |
| 7 | Only the 7 most likely words survive. | same as with None | same as with None | same as with None |
| 8 | Only the 8 most likely words survive. | same as with None | same as with None | same as with None |

*(editor: the text reads "Only the 1 most likely words survive." at 1, as on the page. No context has more than two next words, so 2 to 8 change nothing. A removed word is shown with "—" in place of its percentage.)*

#### Tail trimming — Top-p, every setting (Probability mass 0.10 to 0.99)

*(editor: for every setting the text is the same two sentences with the percentage filled in, "Keep the smallest set of words whose probabilities sum to N%." with N from 10 to 99, followed by "Unlike top-k, this adapts to confidence — when the model is sure, fewer words survive. When uncertain, more do." The table gives, for each Probability mass, the temperatures at which the second word is removed and the panel shows the first word at 100% and the second with "—"; at higher temperatures the panel is the same as with None.)*

| Probability mass | After "think": we 100% · that — | After "should": probably 100% · check — | After "probably": ship 100% · wait — |
|---|---|---|---|
| 0.10 to 0.50 | at every temperature | at every temperature | at every temperature |
| 0.51 to 0.55 | at every temperature | at every temperature | never |
| 0.56 | at Temperature 0.10 to 2.85 | at Temperature 0.10 to 2.85 | never |
| 0.57 | at Temperature 0.10 to 2.45 | at Temperature 0.10 to 2.45 | never |
| 0.58 | at Temperature 0.10 to 2.10 | at Temperature 0.10 to 2.10 | never |
| 0.59 | at Temperature 0.10 to 1.90 | at Temperature 0.10 to 1.90 | never |
| 0.60 | at Temperature 0.10 to 1.70 | at Temperature 0.10 to 1.70 | never |
| 0.61 | at Temperature 0.10 to 1.50 | at Temperature 0.10 to 1.50 | never |
| 0.62 | at Temperature 0.10 to 1.40 | at Temperature 0.10 to 1.40 | never |
| 0.63 | at Temperature 0.10 to 1.30 | at Temperature 0.10 to 1.30 | never |
| 0.64 | at Temperature 0.10 to 1.20 | at Temperature 0.10 to 1.20 | never |
| 0.65 | at Temperature 0.10 to 1.10 | at Temperature 0.10 to 1.10 | never |
| 0.66 | at Temperature 0.10 to 1.00 | at Temperature 0.10 to 1.00 | never |
| 0.67 | at Temperature 0.10 to 0.95 | at Temperature 0.10 to 0.95 | never |
| 0.68 | at Temperature 0.10 to 0.90 | at Temperature 0.10 to 0.90 | never |
| 0.69 | at Temperature 0.10 to 0.85 | at Temperature 0.10 to 0.85 | never |
| 0.70 | at Temperature 0.10 to 0.80 | at Temperature 0.10 to 0.80 | never |
| 0.71 | at Temperature 0.10 to 0.75 | at Temperature 0.10 to 0.75 | never |
| 0.72 | at Temperature 0.10 to 0.70 | at Temperature 0.10 to 0.70 | never |
| 0.73 to 0.74 | at Temperature 0.10 to 0.65 | at Temperature 0.10 to 0.65 | never |
| 0.75 to 0.76 | at Temperature 0.10 to 0.60 | at Temperature 0.10 to 0.60 | never |
| 0.77 | at Temperature 0.10 to 0.55 | at Temperature 0.10 to 0.55 | never |
| 0.78 to 0.79 | at Temperature 0.10 to 0.50 | at Temperature 0.10 to 0.50 | never |
| 0.80 to 0.82 | at Temperature 0.10 to 0.45 | at Temperature 0.10 to 0.45 | never |
| 0.83 to 0.84 | at Temperature 0.10 to 0.40 | at Temperature 0.10 to 0.40 | never |
| 0.85 to 0.87 | at Temperature 0.10 to 0.35 | at Temperature 0.10 to 0.35 | never |
| 0.88 to 0.90 | at Temperature 0.10 to 0.30 | at Temperature 0.10 to 0.30 | never |
| 0.91 to 0.94 | at Temperature 0.10 to 0.25 | at Temperature 0.10 to 0.25 | never |
| 0.95 to 0.96 | at Temperature 0.10 to 0.20 | at Temperature 0.10 to 0.20 | never |
| 0.97 to 0.99 | at Temperature 0.10 to 0.15 | at Temperature 0.10 to 0.15 | never |

*(editor: contexts with one next word and End of chain contexts are not changed by Top-k or Top-p at any setting.)*

#### How did my instinct map to these parameters? — per choice

Your pick: Always pick the highest-probability word
Maps to: temperature → 0 OR top-k where k = 1

Your pick: Pick semi-randomly, according to probabilities
Maps to: temperature = 1 (default)

Your pick: Pick according to probabilities, but also boost the most likely choices
Maps to: temperature < 1

Your pick: Ignore anything below a certain probability threshold
Maps to: top-p

Your pick: Only consider the top N options
Maps to: top-k

Your pick: Goblin mode — ignore the probabilities and pick something random
Maps to: temperature → ∞ (maximum randomness)

#### The bridge

The sampling strategies you just used are more or less the same ones LLMs use to pick each token, but a few other things differ.

Markov chain

LLM

Read context

"think"

Read context

entire conversation so far

Compute distribution

look up one row in a table

Compute distribution

forward pass through billions of parameters — attention, embeddings, feedforward layers, residual connections, layer norms...

Sample next token

32%

16%

11%

Sample next token

same process

32%

16%

11%

The Markov table lookup is a really simple and explainable operation. A forward pass through a neural network is quite a bit more complex. But in either case, the output is the same: a probability distribution of likely next words or tokens.

While sampling is the same, training is radically different. The exponential wall from before (vocabularyN rows) doesn't apply. LLMs trade the explainability of simply tallying words for far more context and far greater capabilities.

#### 100-year-old Tech

*"Is this real tech?" Great question, reader.*

Markov published this idea in 1906. A century later in 2010, n-gram models like this were powering next-word prediction on your phone (SwiftKey, then Apple's QuickType). Around 2015, neural networks — first RNNs, then transformers in 2017 — began to replace the table lookup approach with a learned function, and the rest is... well, it's what we're working on now.
