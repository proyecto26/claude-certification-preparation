# Decide what data you can share with AI

> Source: https://academy.claude.com/courses/ai-fluency-for-scientists/decide-what-data-to-share · 5 min

Some decisions about sharing data with AI are easy. Many are not. Three questions help you decide:

- **Whose data is it?**
- **Could the data identify a person?**
- **Does your agreement with this tool cover this data?**

In this exercise you will work through seven cases to develop your own sharing rules.

### Could the data identify a person?

Exercise: select columns in a sample patient spreadsheet to blur or remove them, and watch how many records remain unique. It teaches that removing direct identifiers isn't enough, since combinations of remaining details can still identify someone.

A patient record that is unique can be matched to a specific person. Click a column name to blur it (make it less exact) or remove it, and watch how many records are still unique.

patients.csv

Your spreadsheet, before you upload it to Claude

| Name<br/>Shown | Record no.<br/>Shown | Birth date<br/>Shown | ZIP code<br/>Shown | Sex<br/>Shown | Group | Marker |
| --- | --- | --- | --- | --- | --- | --- |
| Unique record:<br/>A. Rivera | 4417 | 1961-03-12 | 02139 | F | A | 6.1 |
| Unique record:<br/>B. Chen | 4452 | 1964-11-02 | 02141 | F | B | 5.8 |
| Unique record:<br/>C. Okafor | 4463 | 1968-07-25 | 02139 | F | A | 6.6 |
| Unique record:<br/>D. Novak | 4478 | 1972-01-30 | 02142 | M | B | 6.4 |
| Unique record:<br/>E. Haddad | 4490 | 1975-09-14 | 02138 | M | A | 5.9 |
| Unique record:<br/>F. Lindqvist | 4503 | 1977-05-08 | 02139 | F | B | 7.0 |
| Unique record:<br/>G. Tanaka | 4519 | 1979-12-19 | 02141 | F | A | 5.5 |
| Unique record:<br/>H. Moreau | 4526 | 1934-02-27 | 02139 | M | B | 6.8 |

Unique records: 8 of 8

Names and record numbers are direct identifiers: each one identifies a patient on its own. Remove both columns first.

Made-up patients. A record counts as unique when no other record shows the same combination of name, record number, birth date, ZIP code and sex.

*(interactive: all states captured from the page)*

#### Column header states (each click moves to the next state)

| Column | States |
| --- | --- |
| Name | Shown, Removed |
| Record no. | Shown, Removed |
| Birth date | Shown, Blurred, Removed |
| ZIP code | Shown, Blurred, Removed |
| Sex | Shown, Removed |

Status line after a click: “Name: Removed.” · “Record no.: Removed.” · “Birth date: Blurred.” · “Birth date: Removed.” · “ZIP code: Blurred.” · “ZIP code: Removed.” · “Sex: Removed.” · “Sex: Shown.”

#### Name Removed, Record no. Removed (Birth date, ZIP code, Sex Shown)

| Name | Record no. | Birth date | ZIP code | Sex | Group | Marker |
| --- | --- | --- | --- | --- | --- | --- |
| · | · | 1961-03-12 | 02139 | F | A | 6.1 |
| · | · | 1964-11-02 | 02141 | F | B | 5.8 |
| · | · | 1968-07-25 | 02139 | F | A | 6.6 |
| · | · | 1972-01-30 | 02142 | M | B | 6.4 |
| · | · | 1975-09-14 | 02138 | M | A | 5.9 |
| · | · | 1977-05-08 | 02139 | F | B | 7.0 |
| · | · | 1979-12-19 | 02141 | F | A | 5.5 |
| · | · | 1934-02-27 | 02139 | M | B | 6.8 |

Unique records: 8 of 8

The direct identifiers are removed, but each patient has a different birth date, so every record is still unique.

#### Name Removed, Record no. Removed, Birth date Blurred

| Name | Record no. | Birth date | ZIP code | Sex | Group | Marker |
| --- | --- | --- | --- | --- | --- | --- |
| · | · | 1960s | 02139 | F | A | 6.1 |
| · | · | 1960s | 02141 | F | B | 5.8 |
| · | · | 1960s | 02139 | F | A | 6.6 |
| · | · | 1970s | 02142 | M | B | 6.4 |
| · | · | 1970s | 02138 | M | A | 5.9 |
| · | · | 1970s | 02139 | F | B | 7.0 |
| · | · | 1970s | 02141 | F | A | 5.5 |
| · | · | 1930s | 02139 | M | B | 6.8 |

Unique records: 6 of 8

The highlighted records are still unique: no other patient has the same combination of remaining values.

#### Name Removed, Record no. Removed, Birth date Blurred, ZIP code Blurred

| Name | Record no. | Birth date | ZIP code | Sex | Group | Marker |
| --- | --- | --- | --- | --- | --- | --- |
| · | · | 1960s | 021xx | F | A | 6.1 |
| · | · | 1960s | 021xx | F | B | 5.8 |
| · | · | 1960s | 021xx | F | A | 6.6 |
| · | · | 1970s | 021xx | M | B | 6.4 |
| · | · | 1970s | 021xx | M | A | 5.9 |
| · | · | 1970s | 021xx | F | B | 7.0 |
| · | · | 1970s | 021xx | F | A | 5.5 |
| · | · | 1930s | 021xx | M | B | 6.8 |

Unique records: 1 of 8

Only one patient was born in the 1930s, so that record is still unique.

#### Name Removed, Record no. Removed, Birth date Removed, ZIP code Removed, Sex Removed

| Name | Record no. | Birth date | ZIP code | Sex | Group | Marker |
| --- | --- | --- | --- | --- | --- | --- |
| · | · | · | · | · | A | 6.1 |
| · | · | · | · | · | B | 5.8 |
| · | · | · | · | · | A | 6.6 |
| · | · | · | · | · | B | 6.4 |
| · | · | · | · | · | A | 5.9 |
| · | · | · | · | · | B | 7.0 |
| · | · | · | · | · | A | 5.5 |
| · | · | · | · | · | B | 6.8 |

Unique records: 0 of 8

No record is unique on these five columns, but that doesn’t mean the data is de-identified. You still need to know whose data it is, and whether your agreement covers it. Check with your privacy office before you upload it.

#### Every combination (72 in all): count, highlighted rows and message

| Name and Record no. | Birth date | ZIP code | Sex | Unique records | Highlighted rows | Message |
| --- | --- | --- | --- | --- | --- | --- |
| either one still Shown | any | any | any | 8 of 8 | all | Names and record numbers are direct identifiers: each one identifies a patient on its own. Remove both columns first. |
| both Removed | Shown | any | any | 8 of 8 | all | The direct identifiers are removed, but each patient has a different birth date, so every record is still unique. |
| both Removed | Blurred | Shown | any | 6 of 8 | rows 2, 4, 5, 6, 7, 8 | The highlighted records are still unique: no other patient has the same combination of remaining values. |
| both Removed | Removed | Shown | Shown | 3 of 8 | rows 4, 5, 8 | The highlighted records are still unique: no other patient has the same combination of remaining values. |
| both Removed | Removed | Shown | Removed | 2 of 8 | rows 4, 5 | The highlighted records are still unique: no other patient has the same combination of remaining values. |
| both Removed | Blurred | Blurred or Removed | any | 1 of 8 | row 8 | Only one patient was born in the 1930s, so that record is still unique. |
| both Removed | Removed | Blurred or Removed | any | 0 of 8 | none | No record is unique on these five columns, but that doesn’t mean the data is de-identified. You still need to know whose data it is, and whether your agreement covers it. Check with your privacy office before you upload it. |

### Try it in Claude

#### Sort seven cases

Assume that your institution has approved using an AI tool for unpublished research, but not for patient data.

Drag each card into a bin, or select a card and then its bin.

- A collaborator’s unpublished data, which they emailed to you
- A screenshot of an error message, with patient sample IDs in the background
- Your lab’s own results from a mouse cell line, with no outside agreements
- Human genomic data that you hold under a controlled-access agreement
- A table from a rare disease study, with names removed but ages and dates kept
- A result that your lab may want to patent
- A script with a password or API key in it

Share it

Change it first

Ask first

Don’t share it

7 cards left to sort.

This is our sort, not a rule. Your institution’s policy and your agreements decide. If you were more cautious than we were, that is fine.

*(interactive: all states captured from the page)*

#### After selecting a card

Now select a bin for “A collaborator’s unpublished data, which they emailed to you”.

#### After placing cards

6 cards left to sort.

All cards sorted.

Buttons: Start over · Check answers

#### Check answers — feedback per card

| Card | In the right bin | In any other bin |
| --- | --- | --- |
| A collaborator’s unpublished data, which they emailed to you | Correct. It isn’t yours to share. | Belongs in “Ask first”. It isn’t yours to share. |
| A screenshot of an error message, with patient sample IDs in the background | Correct. The IDs could lead back to a person, and Claude doesn’t need them. Crop the image or paste only the error. | Belongs in “Change it first”. The IDs could lead back to a person, and Claude doesn’t need them. Crop the image or paste only the error. |
| Your lab’s own results from a mouse cell line, with no outside agreements | Correct. They are your lab’s, they identify no one, and the tool is approved for them. In a personal account the answer could be different. | Belongs in “Share it”. They are your lab’s, they identify no one, and the tool is approved for them. In a personal account the answer could be different. |
| Human genomic data that you hold under a controlled-access agreement | Correct. It isn’t yours, and it can identify people. | Belongs in “Don’t share it”. It isn’t yours, and it can identify people. |
| A table from a rare disease study, with names removed but ages and dates kept | Correct. Removing names isn’t enough. In a small group, an age and a date can identify a person. Ask your privacy office or ethics board whether it counts as de-identified. | Belongs in “Ask first”. Removing names isn’t enough. In a small group, an age and a date can identify a person. Ask your privacy office or ethics board whether it counts as de-identified. |
| A result that your lab may want to patent | Correct. Sharing it too early can affect a patent. Ask the office that handles patents at your institution, often called technology transfer, before it goes anywhere new. | Belongs in “Ask first”. Sharing it too early can affect a patent. Ask the office that handles patents at your institution, often called technology transfer, before it goes anywhere new. |
| A script with a password or API key in it | Correct. The password or key could give someone access to your systems, and Claude doesn’t need it. Delete it before you paste the script. | Belongs in “Change it first”. The password or key could give someone access to your systems, and Claude doesn’t need it. Delete it before you paste the script. |

Score line: “1 of 7 in the right bin.” … “7 of 7 in the right bin.”

**Have Claude write the analysis, and run it yourself**

1. Open [claude.ai](https://claude.ai) and start a new chat. This prompt describes a sample dataset and gives Claude none of it.

I have a patient dataset that I can't share with you. Each row is one patient. The columns are: age in years, sex, treatment group (A or B), a blood marker at the start, the same marker at 12 weeks, and whether the patient dropped out.

Make up a stand-in file with 40 rows in this format. Then write code that compares the change in the marker between the two groups, and test it on the stand-in file. Tell me how to run the same code on my real file, on my own computer, outside Claude.





1. Look at what you got. You should have code that runs, and you shared no data to get it. To use this on your own work, replace the list of columns with yours. Run the code outside Claude, and check errors and results for patient or other restricted data before you paste them back.
2. Write your own sharing rules.

In the same chat:

I'm a [your role] and my work focuses on [your research area]. List the kinds of material I probably handle. For each one, suggest whether to share it with an AI tool, change it first, ask first, or not share it, based on three questions: whose is it, could it identify a person, and does my agreement with the tool cover it?

Let me correct the list. Then give it to me as a file called “sharing rules” that I can download.



1. Correct the list, then download the file. Claude doesn’t know your institution’s policy, so mark anything you aren’t sure of as “ask first.” Keep the file where you can find it, because you will give it to Claude later.

### Key takeaway

Before you share anything with an AI tool, ask whose it is, whether it could identify a person, and whether your agreement with the tool covers it.
