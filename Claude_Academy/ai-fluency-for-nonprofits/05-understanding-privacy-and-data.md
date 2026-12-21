# Understanding privacy and data

> Source: https://academy.claude.com/courses/ai-fluency-for-nonprofits/understanding-privacy-and-data · 30 min

**By the end, you'll be able to:**

- Articulate privacy concerns and evaluate AI tools based on their data handling policies
- Practice data hygiene strategies for safely working with sensitive information

### Video: Understanding privacy and data

<!-- visual at 00:00, 00:15 skipped: Anthropic logo, title card and presenter lower-third -->

If you've been hesitant to use AI because you're worried about where your data goes or what happens to sensitive information, we commend you. That concern shows that you're taking your responsibility to your community seriously.

The reality is there's no one-size-fits-all solution here. As with any security conversation, there are trade-offs, risks you balance with real wins for your team. Our hope in this video is to demystify what happens to the data you share with AI, especially when it comes to evaluating different plans and platforms, and draw comparisons to other software you may already use. In the end, you should walk away feeling better equipped to use AI effectively and safely.

In earlier lessons, we talked about the description discernment loop, the fluency competencies that guide the day-to-day interactions you have with AI.

<!-- diagram from video at 01:03 (fade-in: boxes and both directed arcs dimmed) -->
```mermaid
flowchart LR
  subgraph L["Description-Discernmment loop"]
    A["Description"] --> B["Discernment"]
    B --> A
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B dim
  linkStyle 0,1 stroke:#d8d8d0
```

<!-- diagram from video at 01:05 ("Description" box and the top arc bright; "Discernment" box and the returning arc still dimmed) -->
```mermaid
flowchart LR
  subgraph L["Description-Discernmment loop"]
    A["Description"] --> B["Discernment"]
    B --> A
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B dim
  linkStyle 1 stroke:#d8d8d0
```

<!-- diagram from video at 01:06, 01:10 (slide title spelled "Description-Discernmment loop" on screen) -->
```mermaid
flowchart LR
  subgraph L["Description-Discernmment loop"]
    A["Description"] --> B["Discernment"]
    B --> A
  end
```

Privacy concerns operate primarily within the other loop, the delegation diligence loop.

<!-- diagram from video at 01:14, 01:15 (fade-in: boxes and both directed arcs dimmed) -->
```mermaid
flowchart LR
  subgraph L["Delegation-Diligence loop"]
    A["Delegation"] --> B["Diligence"]
    B --> A
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B dim
  linkStyle 0,1 stroke:#d8d8d0
```

<!-- diagram from video at 01:18 (still fading in: "Delegation" solid, top arc grey; "Diligence" and the returning arc still faint) -->
```mermaid
flowchart LR
  subgraph L["Delegation-Diligence loop"]
    A["Delegation"] --> B["Diligence"]
    B --> A
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B dim
  linkStyle 0 stroke:#999999
  linkStyle 1 stroke:#d8d8d0
```

<!-- diagram from video at 01:20 (fully shown) -->
```mermaid
flowchart LR
  subgraph L["Delegation-Diligence loop"]
    A["Delegation"] --> B["Diligence"]
    B --> A
  end
```
This loop teaches us to be thoughtful about what tasks we consider with AI and consider the responsibilities we have when it comes to owning the results of that. So let's dive in.

What happens to data that you share with AI?

<!-- diagram from video at 01:32 -->
```mermaid
flowchart LR
  Q["What happens to data that you share with AI?"]
```

First, remember every software tool you use—your email, your CRM, your spreadsheet program—has rules about data handling: how and where they store your data, how long they keep it, who has access to it, and things like that. With one exception, you can evaluate AI tools similarly to how you evaluate regular software.

The exception and concern when it comes to AI tools is whether or not they train on user data.

<!-- diagram from video at 01:56 -->
```mermaid
flowchart TD
  subgraph T["Training on user data — What does this really mean?"]
    A["Some terms and conditions allow AI companies to use your inputs to train their models."]
    B["AI could learn patterns from your data that influence how it responds to similar questions from other users in the future."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B dim
```

Some terms and conditions allow AI companies to use your inputs to train their models, which means that your data could influence future outputs.

<!-- diagram from video at 02:02, 02:10 -->
```mermaid
flowchart TD
  subgraph T["Training on user data — What does this really mean?"]
    A["Some terms and conditions allow AI companies to use your inputs to train their models."]
    B["AI could learn patterns from your data that influence how it responds to similar questions from other users in the future."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B dim
```

It's important to note that this almost never means someone will get an exact copy of the data you upload to AI. Instead, it means that AI could learn patterns from your data that influence how it responds to similar questions from other users in the future.

<!-- diagram from video at 02:21 -->
```mermaid
flowchart TD
  subgraph T["Training on user data — What does this really mean?"]
    A["Some terms and conditions allow AI companies to use your inputs to train their models."]
    B["AI could learn patterns from your data that influence how it responds to similar questions from other users in the future."]
  end
```

This could mean revealing themes or statistics from your organization's data, even without reproducing your exact words.
Delegation considers this concern and helps us understand how and when to work with AI tools. Platform awareness teaches us that not all tools and plans are built the same. Some companies train on user data, some explicitly don't. Most delete your conversations after a certain time period, and many are a mix of all of the above, offering different settings and payment tiers with different privacy protections. This applies to third-party tools that have AI features too, as they could pass your data back to the AI provider depending on the terms of use you've agreed to.

When you're considering working with AI on a task, it's important to know which policies apply to you. The safest AI doesn't train on user data and has very short data retention windows, usually 30 days or less. For highly sensitive work, it's worth putting these protections in place. For simple brainstorming, it often isn't needed.

<!-- diagram from video at 03:33 -->
```mermaid
flowchart TD
  subgraph P["Privacy information"]
    A["Find data policy at: privacy.claude.com and trust.anthropic.com."]
    B["Other companies should have similar resources. If they don't, that might be a red flag."]
    C["Problem Awareness and Task Delegation teach us to break them down into what AI or humans can do."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B,C dim
```

For Anthropic's Claude, you can find data policy information at privacy.claude.com and trust.anthropic.com and adjust privacy settings in their apps.

<!-- diagram from video at 03:35 -->
```mermaid
flowchart TD
  subgraph P["Privacy information"]
    A["Find data policy at: privacy.claude.com and trust.anthropic.com."]
    B["Other companies should have similar resources. If they don't, that might be a red flag."]
    C["Problem Awareness and Task Delegation teach us to break them down into what AI or humans can do."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B,C dim
```

Other companies should have similar resources. If they don't, that might be a red flag.

<!-- diagram from video at 03:45 -->
```mermaid
flowchart TD
  subgraph P["Privacy information"]
    A["Find data policy at: privacy.claude.com and trust.anthropic.com."]
    B["Other companies should have similar resources. If they don't, that might be a red flag."]
    C["Problem Awareness and Task Delegation teach us to break them down into what AI or humans can do."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C dim
```

Problem awareness and task delegation teaches us to break tasks down into their component parts, to understand what AI can do and what humans can do. Many times you can get the full benefit of AI without the risk of sharing highly sensitive information. It just requires a bit of advanced planning.

<!-- diagram from video at 03:51 -->
```mermaid
flowchart TD
  subgraph P["Privacy information"]
    A["Find data policy at: privacy.claude.com and trust.anthropic.com."]
    B["Other companies should have similar resources. If they don't, that might be a red flag."]
    C["Problem Awareness and Task Delegation teach us to break them down into what AI or humans can do."]
  end
```

Let's walk through a real scenario. I want to show you how to approach a task that involves highly sensitive data, the kind where one mistake could potentially cause harm. Imagine you run a food bank serving families in your community.

<!-- diagram from video at 04:19 -->
```mermaid
flowchart TD
  subgraph S["Data analysis scenario — Food Bank Services for Families"]
    A["Imagine you run a food bank serving families in your community."]
    B["You've conducted a survey of clients to understand their needs and experiences accessing your services."]
    C["You want to analyze this data to identify patterns and improve your programs."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B,C dim
```

You've conducted a survey of clients to understand their needs and experiences accessing your services.

<!-- diagram from video at 04:24 -->
```mermaid
flowchart TD
  subgraph S["Data analysis scenario — Food Bank Services for Families"]
    A["Imagine you run a food bank serving families in your community."]
    B["You've conducted a survey of clients to understand their needs and experiences accessing your services."]
    C["You want to analyze this data to identify patterns and improve your programs."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C dim
```

You want to analyze this data to identify patterns and improve your programs.

<!-- diagram from video at 04:28, 04:30 -->
```mermaid
flowchart TD
  subgraph S["Data analysis scenario — Food Bank Services for Families"]
    A["Imagine you run a food bank serving families in your community."]
    B["You've conducted a survey of clients to understand their needs and experiences accessing your services."]
    C["You want to analyze this data to identify patterns and improve your programs."]
  end
```

This is exactly the kind of work where AI could be incredibly helpful and where diligence is essential. If there is a breach that compromised the security of this data, or if it ended up in a training set, you risk exposing personal information of vulnerable groups.

Here's what your raw data might look like: names, contact information, details about household income, employment status, and answers to survey questions.

<!-- diagram from video at 04:50 (top of the sheet with its header row) -->
*(on screen at 04:50, spreadsheet "food_bank_client_survey.numbers", Sheet 1, table title "food_bank_client_survey (1)"; the top of the sheet with its header row and the first 21 rows, before it starts scrolling; the last header is cut off at the window edge; each Email cell holds an e-mail address, written here as "(e-mail address)")*

| First Name | Last Name | Email | Phone | Address | City | Zip Code | Household Size | Monthly Income | Employment Status | SNAP Benefits | Frequency of Vis… |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Maria | Santos | (e-mail address) | 555-234-8901 | 1247 Oak Street | Riverside | 92501 | 4 | $1850.00 | Part-time | Yes | Weekly |
| James | Thompson | (e-mail address) | 555-876-4532 | 892 Maple Avenue Apt 3B | Riverside | 92503 | 2 | $940.00 | Unemployed | Yes | Bi-weekly |
| Nguyen | Thi Lan | (e-mail address) | 555-345-7821 | 2156 Pine Road | Corona | 92879 | 6 | $2100.00 | Full-time | No | Monthly |
| Robert | Williams | (e-mail address) | 555-912-6734 | 445 Cedar Lane | Riverside | 92506 | 1 | $780.00 | Disabled | Yes | Weekly |
| Sandra | Okonkwo | (e-mail address) | 555-623-1987 | 3321 Birch Street | Moreno Valley | 92553 | 5 | $1650.00 | Part-time | Yes | Bi-weekly |
| Michael | Chen | (e-mail address) | 555-478-2341 | 1890 Elm Drive | Riverside | 92504 | 3 | $1200.00 | Unemployed | Pending | Weekly |
| Patricia | Rodriguez | (e-mail address) | 555-789-4561 | 567 Willow Court | Corona | 92882 | 7 | $2400.00 | Full-time | No | Monthly |
| David | Johnson | (e-mail address) | 555-234-6789 | 2234 Spruce Avenue | Riverside | 92507 | 2 | $850.00 | Disabled | Yes | Bi-weekly |
| Fatima | Al-Hassan | (e-mail address) | 555-567-8923 | 789 Aspen Way Apt 12 | Moreno Valley | 92551 | 4 | $1100.00 | Part-time | Yes | Weekly |
| Thomas | Martinez | (e-mail address) | 555-891-2345 | 1456 Redwood Street | Riverside | 92509 | 3 | $1550.00 | Full-time | No | Monthly |
| Grace | Kim | (e-mail address) | 555-432-7865 | 3678 Chestnut Lane | Corona | 92880 | 2 | $920.00 | Unemployed | Yes | Weekly |
| William | Brown | (e-mail address) | 555-654-3219 | 890 Sycamore Drive | Riverside | 92502 | 1 | $650.00 | Disabled | Yes | Weekly |
| Elena | Petrov | (e-mail address) | 555-321-9876 | 2567 Walnut Avenue | Moreno Valley | 92555 | 4 | $1750.00 | Part-time | No | Bi-weekly |
| Charles | Davis | (e-mail address) | 555-789-1234 | 1123 Magnolia Street | Riverside | 92505 | 2 | $1050.00 | Part-time | Yes | Bi-weekly |
| Rosa | Hernandez | (e-mail address) | 555-456-7891 | 4456 Laurel Court Apt 7 | Corona | 92881 | 5 | $1900.00 | Full-time | No | Monthly |
| Anthony | Washington | (e-mail address) | 555-123-4567 | 1789 Hickory Lane | Riverside | 92501 | 3 | $1350.00 | Part-time | Yes | Weekly |
| Linda | Nguyen | (e-mail address) | 555-234-5678 | 2345 Birch Road | Corona | 92879 | 5 | $1600.00 | Full-time | No | Bi-weekly |
| Mohammed | Ali | (e-mail address) | 555-345-6789 | 3456 Cedar Avenue | Moreno Valley | 92553 | 6 | $1900.00 | Full-time | No | Monthly |
| Jennifer | Garcia | (e-mail address) | 555-456-7890 | 4567 Pine Street Apt 2A | Riverside | 92504 | 2 | $750.00 | Unemployed | Yes | Weekly |
| Kevin | Lee | (e-mail address) | 555-567-8901 | 5678 Oak Drive | Corona | 92880 | 4 | $2200.00 | Full-time | No | Monthly |
| Dorothy | Jackson | (e-mail address) | 555-678-9012 | 6789 Maple Court | Riverside | 92506 | 1 | $720.00 | Retired | Yes | Weekly |

<!-- diagram from video at 05:00 -->
*(on screen at 05:00, spreadsheet "food_bank_client_survey.numbers", Sheet 1; the sheet is scrolling down here, so no header row is visible, and it scrolls through many more rows of the same kind; these are the 25 rows legible at 05:00)*

| | | | | | | | | | | | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rachel | Murphy | rmurphy@outlook.com | 555-890-1238 | 3680 Maple Court | Riverside | 92509 | 4 | $1650.00 | Part-time | Yes | Bi-weekly |
| Jerry | Bailey | jbailey@yahoo.com | 555-901-2349 | 4791 Elm Street | Corona | 92879 | 2 | $920.00 | Retired | Yes | Bi-weekly |
| Nicole | Rivera | nrivera2023@email.com | 555-012-3460 | 5802 Willow Avenue Apt 2 | Riverside | 92501 | 3 | $1100.00 | Unemployed | Yes | Weekly |
| Terry | Cooper | tcooper@gmail.com | 555-123-4572 | 6913 Spruce Lane | Moreno Valley | 92553 | 5 | $1800.00 | Full-time | No | Monthly |
| Catherine | Richardson | crichardson@hotmail.com | 555-234-5683 | 7024 Redwood Drive | Riverside | 92504 | 1 | $640.00 | Retired | Yes | Weekly |
| Ralph | Cox | rcox_rv@outlook.com | 555-345-6794 | 8135 Chestnut Street | Corona | 92880 | 4 | $1500.00 | Part-time | Yes | Weekly |
| Ann | Howard | ahoward88@yahoo.com | 555-456-7905 | 9246 Walnut Court | Riverside | 92506 | 2 | $870.00 | Unemployed | Pending | Weekly |
| Sean | Ward | sward@email.com | 555-567-8906 | 1579 Magnolia Lane Apt 7 | Moreno Valley | 92551 | 3 | $1250.00 | Part-time | Yes | Bi-weekly |
| Janice | Torres | jtorres2024@gmail.com | 555-678-9017 | 2680 Laurel Road | Riverside | 92507 | 6 | $2150.00 | Full-time | No | Monthly |
| Louis | Peterson | lpeterson@hotmail.com | 555-789-0128 | 3791 Hickory Avenue | Corona | 92882 | 1 | $700.00 | Disabled | Yes | Weekly |
| Judith | Gray | jgray_55@outlook.com | 555-890-1239 | 4802 Birch Street | Riverside | 92503 | 2 | $980.00 | Part-time | Yes | Bi-weekly |
| Willie | Ramirez | wramirez@yahoo.com | 555-901-2350 | 5913 Cedar Court | Moreno Valley | 92555 | 4 | $1350.00 | Part-time | Yes | Weekly |
| Theresa | James | tjames2023@email.com | 555-012-3461 | 6024 Pine Lane | Riverside | 92509 | 3 | $1150.00 | Unemployed | Yes | Weekly |
| Arthur | Watson | awatson@gmail.com | 555-123-4573 | 7135 Oak Road Apt 10 | Corona | 92879 | 1 | $660.00 | Retired | Yes | Weekly |
| Gloria | Brooks | gbrooks@hotmail.com | 555-234-5684 | 8246 Maple Drive | Riverside | 92501 | 5 | $1700.00 | Full-time | No | Bi-weekly |
| Randy | Kelly | rkelly_rv@outlook.com | 555-345-6795 | 9357 Elm Avenue | Moreno Valley | 92553 | 2 | $890.00 | Unemployed | Yes | Weekly |
| Janet | Sanders | jsanders88@yahoo.com | 555-456-7906 | 1680 Willow Street | Riverside | 92504 | 4 | $1550.00 | Part-time | Yes | Bi-weekly |
| Carl | Price | cprice@email.com | 555-567-8907 | 2791 Spruce Court | Corona | 92880 | 1 | $720.00 | Disabled | Yes | Weekly |
| Marie | Bennett | mbennett2024@gmail.com | 555-678-9018 | 3802 Redwood Lane Apt 5 | Riverside | 92506 | 3 | $1200.00 | Part-time | Yes | Weekly |
| Joe | Wood | jwood@hotmail.com | 555-789-0129 | 4913 Chestnut Drive | Moreno Valley | 92551 | 2 | $950.00 | Part-time | Yes | Bi-weekly |
| Shirley | Barnes | sbarnes_55@outlook.com | 555-890-1240 | 5024 Walnut Avenue | Riverside | 92507 | 5 | $1900.00 | Full-time | No | Monthly |
| Juan | Ross | jross@yahoo.com | 555-901-2351 | 6135 Magnolia Court | Corona | 92882 | 4 | $1400.00 | Part-time | Yes | Weekly |
| Virginia | Henderson | vhenderson2023@email.co | 555-012-3462 | 7246 Laurel Street | Riverside | 92503 | 1 | $630.00 | Retired | Yes | Weekly |
| Peter | Coleman | pcoleman@gmail.com | 555-123-4574 | 8357 Hickory Lane | Moreno Valley | 92555 | 3 | $1300.00 | Unemployed | Pending | Weekly |
| Brenda | Jenkins | bjenkins@hotmail.com | 555-234-5685 | 9468 Birch Road Apt 1 | Riverside | 92509 | 2 | $880.00 | Part-time | Yes | Bi-weekly |

<!-- diagram from video at 05:02 (last position of the scroll) -->
*(on screen at 05:02, the scrolling stops here; the window shows the last 8 rows of the 05:00 block above, from Carl Price to Brenda Jenkins, followed by these 16 rows and one more row cut off at the bottom edge; no header row is visible; each Email cell holds an e-mail address, written here as "(e-mail address)")*

| | | | | | | | | | | | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Harold | Perry | (e-mail address) | 555-345-6796 | 1791 Cedar Street | Corona | 92879 | 4 | $1650.00 | Full-time | No | Monthly |
| Pamela | Powell | (e-mail address) | 555-456-7907 | 2802 Pine Court | Riverside | 92501 | 1 | $690.00 | Disabled | Yes | Weekly |
| Douglas | Long | (e-mail address) | 555-567-8908 | 3913 Oak Lane | Moreno Valley | 92553 | 5 | $1850.00 | Part-time | Yes | Bi-weekly |
| Frances | Patterson | (e-mail address) | 555-678-9019 | 4024 Maple Avenue Apt 8 | Riverside | 92504 | 2 | $920.00 | Unemployed | Yes | Weekly |
| Gerald | Hughes | (e-mail address) | 555-789-0130 | 5135 Elm Drive | Corona | 92880 | 3 | $1150.00 | Part-time | Yes | Weekly |
| Alice | Flores | (e-mail address) | 555-890-1241 | 6246 Willow Court | Riverside | 92506 | 4 | $1500.00 | Full-time | No | Bi-weekly |
| Raymond | Washington | (e-mail address) | 555-901-2352 | 7357 Spruce Road | Moreno Valley | 92551 | 1 | $650.00 | Retired | Yes | Weekly |
| Ruby | Butler | (e-mail address) | 555-012-3463 | 8468 Redwood Avenue | Riverside | 92507 | 3 | $1250.00 | Unemployed | Yes | Weekly |
| Bobby | Simmons | (e-mail address) | 555-123-4575 | 9579 Chestnut Lane Apt 12 | Corona | 92882 | 5 | $1950.00 | Full-time | No | Monthly |
| Martha | Foster | (e-mail address) | 555-234-5686 | 1802 Walnut Drive | Riverside | 92503 | 2 | $870.00 | Part-time | Yes | Bi-weekly |
| Johnny | Gonzales | (e-mail address) | 555-345-6797 | 2913 Magnolia Road | Moreno Valley | 92555 | 4 | $1400.00 | Part-time | Yes | Weekly |
| Debra | Bryant | (e-mail address) | 555-456-7908 | 3024 Laurel Lane | Riverside | 92509 | 1 | $710.00 | Disabled | Yes | Weekly |
| Jack | Alexander | (e-mail address) | 555-567-8909 | 4135 Hickory Street | Corona | 92879 | 3 | $1100.00 | Unemployed | Pending | Weekly |
| Helen | Russell | (e-mail address) | 555-678-9020 | 5246 Birch Court Apt 3 | Riverside | 92501 | 2 | $980.00 | Part-time | Yes | Bi-weekly |
| Adam | Griffin | (e-mail address) | 555-789-0131 | 6357 Cedar Avenue | Moreno Valley | 92553 | 5 | $1750.00 | Full-time | No | Monthly |
| Lillian | Diaz | (e-mail address) | 555-890-1242 | 7468 Pine Street | Riverside | 92504 | 1 | $640.00 | Retired | Yes | Weekly |

How do you approach the task? The delegation diligence loop holds the answer.

First, you can break down the task using problem awareness. Think critically. What do you actually need to learn from this data? You're probably looking at individual stories on your own, but for your work with AI, you're likely trying to identify patterns across your whole client base. Understanding your actual goal helps you figure out what information you truly need. And in this case, it's pretty clear that one of the biggest risks—sharing personal identifying information with AI—is actually completely unnecessary.

In this case, you might recognize that the insights you need don't require personal information at all. Or similarly, maybe you need zip codes for geographic analysis but can drop everything else. Again, if you're using a model that doesn't train on user data, you can evaluate these decisions similarly to how you would evaluate adding this information to another cloud-based tool. It's safest to delete personal data columns in your spreadsheet, but you should always work backwards from your end goal, using platform awareness and task delegation to make an informed decision about the risks in your particular situation.

Now, even though you've stripped out identifying information, it's a good practice to apply platform awareness when choosing your AI tool. Not all AI tools and not all plan types are created equal for this kind of work. For highly sensitive data analysis, you want AI that doesn't train on your inputs, strong data retention policies, or better yet, immediate deletion, also known as zero data retention or ZDR.

It's tempting to click through terms and conditions. They're long and full of legalese, but in this case, it's how you can feel confident you've done your part to minimize risk. You could even drop all of the terms and conditions and the privacy policy into an AI conversation and ask questions. Remember to ask for citations if you do this so that you can check their original text to verify.

As you work with AI, using the description discernment loop to refine your result, you may eventually get to a place where you have a full report. Here's where the diligence part of the loop comes in. Consider transparency diligence: who needs to know AI was involved in this analysis and how? As well as deployment diligence, meaning you verify the patterns against your own observations. You don't share the analysis without this context, and if you're writing a grant or report based on these insights, you own those claims.

Let's recap. Without AI fluency, you would have uploaded identifying data to an AI that trains on and retains user data. But by taking a few extra minutes, you're able to reduce the risk by choosing a safe tool or making yours safer and stripping personal information out of your data. Importantly, you still accomplished your survey analysis goals.

Now, I know what some of you might be thinking: but what if I make a mistake? What if I accidentally share something I shouldn't have? This happens, and it's good to know your options. If you realize you've shared something in a place you shouldn't, there are a few steps you should take.

<!-- diagram from video at 08:18 -->
```mermaid
flowchart TD
  subgraph W["What if something goes wrong?"]
    A["Delete the conversation."]
    B["Request full data deletion<br/>privacy.claude.com"]
    C["Follow your organization's protocols."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B,C dim
```

First, delete the conversation.

<!-- diagram from video at 08:24, 08:27 -->
```mermaid
flowchart TD
  subgraph W["What if something goes wrong?"]
    A["Delete the conversation."]
    B["Request full data deletion<br/>privacy.claude.com"]
    C["Follow your organization's protocols."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B,C dim
```

Most AI platforms let you delete individual conversations from your history. Look for the delete or trash icon on your conversation list. Second, for particularly sensitive situations, you can request data deletion.

<!-- diagram from video at 08:36 -->
```mermaid
flowchart TD
  subgraph W["What if something goes wrong?"]
    A["Delete the conversation."]
    B["Request full data deletion<br/>privacy.claude.com"]
    C["Follow your organization's protocols."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C dim
```

Many providers have processes for this. For Claude, you can find more information at privacy.claude.com. Other platforms should list similar options in their privacy policies or help centers. Third, follow your organization's protocols.

<!-- diagram from video at 08:54 -->
```mermaid
flowchart TD
  subgraph W["What if something goes wrong?"]
    A["Delete the conversation."]
    B["Request full data deletion<br/>privacy.claude.com"]
    C["Follow your organization's protocols."]
  end
```

If your workplace has guidelines about data handling, let the appropriate person know. Think of this like any software you use. If you accidentally sent a sensitive email to the wrong person, you'd have steps in place to take. Same principle here.
Let's wrap up with three takeaways to bring back to your organization.

<!-- diagram from video at 09:12 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways — Apply core privacy principles:"]
    A["1. Don't share what you can't afford to lose."]
    B["2. Different tools, different rules."]
    C["3. Consider Problem and Platform Awareness and Task Delegation."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B,C dim
```

First, while AI does introduce new privacy risks, particularly around training, many of the fundamental principles of data protection still apply. Don't share what you can't afford to lose.

<!-- diagram from video at 09:28 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways — Apply core privacy principles:"]
    A["1. Don't share what you can't afford to lose."]
    B["2. Different tools, different rules."]
    C["3. Consider Problem and Platform Awareness and Task Delegation."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B,C dim
```

Remove identifying information and choose tools with privacy protections that match your data's sensitivity. You know your data better than anyone, and you already make judgments about sensitivity when you choose between email, encrypted messaging, or in-person conversations.

Second, different tools, different rules.

<!-- diagram from video at 09:48 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways — Apply core privacy principles:"]
    A["1. Don't share what you can't afford to lose."]
    B["2. Different tools, different rules."]
    C["3. Consider Problem and Platform Awareness and Task Delegation."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C dim
```

The free AI you use to brainstorm event themes is not the same as the paid account with strict data protection policies. Match your tool to your task. Tools with protection allow for safer sharing of sensitive data.

And finally, as we saw in this example, safe AI use isn't about avoiding it. It's about using it responsibly. Take care to consider problem and platform awareness and task delegation before embarking on a new project with AI.

<!-- diagram from video at 10:12 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways — Apply core privacy principles:"]
    A["1. Don't share what you can't afford to lose."]
    B["2. Different tools, different rules."]
    C["3. Consider Problem and Platform Awareness and Task Delegation."]
  end
```

This stuff is heavy and it's confusing, but you've already taken the most important step: asking questions. That's what responsible AI use looks like. It's not about having all the answers. It's about knowing what to check before you start and continuing to learn along the way.

<!-- visual at 10:42, 10:55 skipped: "UP NEXT: Data Analysis with AI" card and GivingTuesday/Anthropic end card -->

**Summary:** This video addresses one of the most common concerns nonprofit professionals
have about AI: data privacy. You'll learn what actually happens to data you
share with AI tools, how to evaluate different platforms and plans for their
privacy protections, and how to prepare sensitive data for safe AI use.

### Key takeaways

- **AI introduces new privacy considerations—particularly around training** : Some AI uses your inputs to train future models, which means patterns from your data could influence future outputs.
- **Different tools have different rules** : The free AI you use to brainstorm event themes is not the same as a paid account with strict data retention policies. Match your tool to your task—tools with more protection allow for safer sharing of sensitive data.
- **Safe AI use isn't about avoiding it—it's about using it responsibly** : Apply Problem Awareness and Platform Awareness before starting a new project. Often you can get full benefit from AI without sharing sensitive information by breaking tasks into component parts
- **You can often remove identifying information entirely** : For pattern analysis, you likely don't need names, contact details, or other PII. Work backwards from your actual goal to determine what data is truly necessary
- **If something goes wrong, you have options** : Delete the conversation, request data deletion through the platform's privacy process, and follow your organization's protocols

#### A note on Claude's privacy settings

For Claude specifically, you can find detailed data policy information at
[privacy.claude.com](https://privacy.claude.com) and
[trust.anthropic.com](https://trust.anthropic.com). You can adjust your
privacy settings directly in the Claude app, including opting out of having
your conversations used for training. Other AI providers should have similar
resources—if they don't, that may be a red flag.

### Exercises

Exercise 1

Exercise 2

#### Evaluating data sensitivity

This exercise helps you develop judgment about what data is safe to share with AI tools.

**Part I: Review sample data**

Choose one of the following scenarios that's most relevant to your work:

- A spreadsheet of donor giving history with names, amounts, and contact information
- Survey responses from program participants including demographic details
- A grant report draft containing beneficiary stories and outcome data

**Part II: Annotate for sensitivity**

For your chosen scenario, identify:

- Which fields or sections contain personally identifiable information (PII)?
- Which information is essential for the analysis you want to do?
- Which information could be removed or anonymized without losing analytical value?
- What's the worst-case scenario if this data were exposed?

**Part III: Plan your approach**

- What would you remove or modify before sharing with AI?
- What tool/plan tier would be appropriate for this level of sensitivity?
- What verification steps would you take after receiving AI's analysis?

*(interactive: all states captured from the page)*

#### Exercise 2

**Practicing data hygiene**

This exercise walks you through actually preparing sensitive data for safe AI use.

**Part I: Choose your document**

Select a real document from your work that contains some sensitive information (or create a realistic sample). This could be:

- A program report with client details
- A donor communication draft referencing specific giving amounts
- Meeting notes that mention staff or volunteer names

**Part II: Sanitize the document**

Work through the document and:

- Replace names with generic identifiers (Person A, Donor 1, etc.)
- Remove or generalize location details if not essential
- Strip contact information entirely
- Consider whether specific dollar amounts need to be exact or could be ranges

**Part III: Test with AI**

Share your sanitized document with AI and ask a question relevant to your work. Reflect:

- Did removing identifying information limit AI's ability to help you?
- What additional context did you need to provide to compensate?
- Are you comfortable with the level of information you shared?

### Lesson reflection

- How does thinking about AI privacy compare to how you already think about other software tools (email, cloud storage, CRMs)?
- What's one change you'll make to how you approach sharing data with AI based on this lesson?
