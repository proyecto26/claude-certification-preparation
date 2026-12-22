# Project overview

> Source: https://academy.claude.com/courses/building-with-the-claude-api/project-overview · 2 min

### Video: Project overview

To learn more about tools, we are going to set ourselves a little goal. This is going to be a small project that we implement inside of a Jupyter Notebook. We are going to try to teach Claude how to set reminders that occur at some point in time in the future.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "Goal for Tool Use" with three bullets on the left; on the right a red panel with a chat app mockup: a bubble "You", a bubble "AI", an empty input field and a "Send" button, drawn below)*

- We want to teach Claude to set reminders
- Will require us to implement 3-4 custom tools
- For now, we’ll focus on just one tool

<!-- diagram from video at 00:00 -->
```mermaid
flowchart TB
    subgraph APP[" "]
        Y["You<br/>Set a reminder for my doctor’s appointment. It’s a week from Thursday."]
        AI["AI<br/>OK, I will remind you."]
        SEND["Send"]
    end
```

This is going to require us to implement several different tools. And for right now, we're just going to focus on one tool at a time, but just know that we're going to eventually have to deal with multiple tools. So I want to eventually be able to send a message to Claude of something like, set a reminder for my doctor's appointment, it's a week from Thursday.

And I want Claude to respond with something like, okay, I will remind you at that point in time. When you first look at this task, you might think it seems really easy, but it turns out that there are actually several different challenges that we're going to need to tackle, and we're going to solve all of them through the use of tools.

<!-- diagram from video at 00:56 -->
*(on screen at 00:56: slide "Why is this hard?" with three bullets on the left; the chat app mockup on the right is unchanged)*

- Claude might know the current date, but not the exact time
- Claude doesn’t always handle time-based addition well, especially if looking many days into the future
- Claude doesn’t know how to set a reminder!

So in particular, Claude does know the current date. In other words, if you open up a prompt right now, you could ask it what the current date is, and it will give you an exactly correct answer. However, Claude doesn't always know the exact time of day. So if we were to ask Claude to do something like, set a reminder for 24 hours from now, expecting it to be exactly 24 hours, Claude doesn't really know what 24 hours from now actually is, because it doesn't know the current time.

Secondly, Claude does not always perfectly handle time-based addition. So if I were to ask it, what is 379 days from January 13th, 1973? Claude will very often give you the correct answer, but sometimes it will get that addition incorrect. And finally, Claude just doesn't know what it means to set a reminder. It has no concept of it. It does know conceptually what setting a reminder is, but there's no mechanism inside of Claude whatsoever for setting reminders in the future. So to solve each of these issues, we are going to make a dedicated tool. So we have three issues right here. We are going to make three separate tools, one at a time. Here's what each tool is going to do.

<!-- diagram from video at 01:55 -->
```mermaid
flowchart LR
    HD["Tools We Need"]
    subgraph T1["Get the current date time"]
        B1["Claude needs to know<br/>the current date and<br/>time"]
    end
    subgraph T2["Add duration to date time"]
        B2["Claude isn’t perfect<br/>with date time addition"]
    end
    subgraph T3["Set a reminder"]
        B3["Need a way to set a<br/>reminder"]
    end
```

We're going to have a very simple tool that we're going to get started with. It's going to help us understand what tool calling is all about.

Its only job is to get the current date time. So that means the current date plus the time. The second tool we will make will add a duration to a date time. So this will allow us to say something like take the current date and add 20 days to it. And what would the resulting day be? And then finally, we will make a reminder setting tool as well.

### Lesson notes

We're going to build a practical project that teaches Claude how to set reminders for future dates. This might sound simple at first, but it reveals several interesting challenges that we'll solve using custom tools.

![In a chat, a user asks for a reminder for a doctor's appointment a week from Thursday, a goal that takes 3 to 4 custom tools.](images/0b1a7a20c9a0.png)

The goal is straightforward: we want to be able to tell Claude "Set a reminder for my doctor's appointment. It's a week from Thursday" and have Claude respond with "OK, I will remind you." But to make this work, we need to address some limitations in how Claude handles time and reminders.

### Why This Is Challenging

While Claude knows the current date, there are three specific problems we need to solve:

- **Limited time awareness:** Claude might know the current date, but not the exact time
- **Date calculation issues:** Claude doesn't always handle time-based addition well, especially when looking many days into the future
- **No reminder capability:** Claude doesn't know how to set a reminder - it has no built-in mechanism for this

Each of these limitations represents a gap between what Claude can do naturally and what we need for our reminder system. Tools are how we bridge these gaps.

### Tools We Need

![The three tools to build: get the current date time, add duration to date time, and set a reminder, described below.](images/d1042ce4670e.png)

We'll create three separate tools to handle each challenge:

- **Get the current date time:** Claude needs to know the current date and time precisely
- **Add duration to date time:** Claude isn't perfect with date time addition, so we'll give it a reliable tool for this
- **Set a reminder:** We need a way to actually set a reminder in the system

We'll implement these tools one at a time, starting with the simplest one. This approach lets us understand how tool calling works before building more complex functionality. By the end, Claude will be able to handle natural language requests like "remind me in a week" by combining these tools to calculate the exact time and set the reminder.

This project demonstrates a key principle of working with AI: when the model has limitations, we extend its capabilities through tools rather than trying to work around those limitations in our prompts.
