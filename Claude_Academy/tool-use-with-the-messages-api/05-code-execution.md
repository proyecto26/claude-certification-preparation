# Code execution: Claude runs the code it writes

> Source: https://academy.claude.com/courses/tool-use-with-the-messages-api/code-execution · 8 min

### Video: Code execution: Claude runs the code it writes

<!-- visual at 00:00 skipped: title card "Code execution: Claude runs the code it writes" -->

Asking a model to eyeball 12 spreadsheets is a recipe for confident nonsense.

<!-- diagram from video at 00:04 (twelve file tiles) -->
```mermaid
flowchart TB
  F1["station_01.csv"] ~~~ F2["station_02.csv"] ~~~ F3["station_03.csv"] ~~~ F4["station_04.csv"]
  F5["station_05.csv"] ~~~ F6["station_06.csv"] ~~~ F7["station_07.csv"] ~~~ F8["station_08.csv"]
  F9["station_09.csv"] ~~~ F10["station_10.csv"] ~~~ F11["station_11.csv"] ~~~ F12["station_12.csv"]
  F1 ~~~ F5 ~~~ F9
```

<!-- diagram from video at 00:06 (quote card and warning icon added) -->
```mermaid
flowchart LR
  subgraph FILES[" "]
    direction LR
    F1["station_01.csv"] ~~~ F2["station_02.csv"] ~~~ F3["station_03.csv"] ~~~ F4["station_04.csv"]
    F5["station_05.csv"] ~~~ F6["station_06.csv"] ~~~ F7["station_07.csv"] ~~~ F8["station_08.csv"]
    F9["station_09.csv"] ~~~ F10["station_10.csv"] ~~~ F11["station_11.csv"] ~~~ F12["station_12.csv"]
  end
  FILES ~~~ Q["(Claude spark icon) #quot;Station 4 peaked at 118%.#quot;<br/>ILLUSTRATIVE"]
  Q ~~~ W["(red warning-triangle icon)"]
```

Letting it write pandas and run it is arithmetic.

<!-- diagram from video at 00:08 (code card added under the warning icon) -->
*(on screen at 00:08, the file tiles, the quote card "Station 4 peaked at 118%." and the warning icon, plus this code card)*

```python
df = pd.concat(map(pd.read_csv, files))
over = df[df.flow > df.design_capacity]
print(over.groupby("station").month.unique())
```

<!-- visual at 00:11 skipped: section card "The sandbox" -->

Let's look at how code execution works. Code execution is a server-side tool.

<!-- diagram from video at 00:17 (empty sandbox box) -->
```mermaid
flowchart LR
  S["(box icon) sandbox"]
```

Sandboxed Python and Bash on Anthropic's infrastructure.

<!-- diagram from video at 00:20 (python and bash chips) -->
```mermaid
flowchart LR
  subgraph S["(box icon) sandbox"]
    P["python"] ~~~ B["bash"]
  end
```

The sandbox has no outbound network and comes with the usual analysis libraries pre-installed.

<!-- diagram from video at 00:23 (globe with a cross outside the box) -->
```mermaid
flowchart LR
  subgraph S["(box icon) sandbox"]
    P["python"] ~~~ B["bash"]
  end
  S ~~~ G["(globe icon with a red ✕)"]
```

<!-- diagram from video at 00:25 (library chips filled in) -->
```mermaid
flowchart LR
  subgraph S["(box icon) sandbox"]
    P["python"] ~~~ B["bash"]
    PD["pandas"] ~~~ NP["numpy"] ~~~ MP["matplotlib"] ~~~ SP["scipy"]
  end
  S ~~~ G["(globe icon with a red ✕)"]
```

Adding it is one entry into your tools list.

<!-- diagram from video at 00:29 (tools slide) -->
```python
tools=[
    {"type": "code_execution_20260120", "name": "code_execution"},
]
```

I'm grabbing the current type string from the tool reference, and you should too, because there are three current versions.

<!-- diagram from video at 00:30 (the entry highlighted, caption "AS OF SEPTEMBER 2026") -->
*(on screen at 00:30, same slide with the `{"type": "code_execution_20260120", "name": "code_execution"},` line highlighted and the caption "AS OF SEPTEMBER 2026")*

```python
tools=[
    {"type": "code_execution_20260120", "name": "code_execution"},
]
```

Python state only carries between turns on code_execution_20260120 or later, and this demo relies on it.

Data goes in through the Files API.

<!-- diagram from video at 00:45 (Files API pill) -->
```mermaid
flowchart LR
  FA["(file icon) Files API"]
```

You upload it once and then reference the file with a container_upload content block in your message.

<!-- diagram from video at 00:48 (one small arrow from the Files API pill to a black file_id chip; the upload code card under them) -->
```mermaid
flowchart LR
  FA["(file icon) Files API"] --> FI["file_id: &quot;file_011CN…&quot;"]
```

*(on screen at 00:48, under the pill and the chip, this code card)*

```python
f = client.files.upload(file=open("station_07.csv", "rb"))
messages=[{"role": "user", "content": [
    {"type": "text", "text": "Find any month a station exceeded design capacity."},
    {"type": "container_upload", "file_id": f.id},
]}]
```

<!-- diagram from video at 00:51 (container_upload line highlighted) -->
*(on screen at 00:51, the pill, the arrow and the chip unchanged, same card with the `{"type": "container_upload", "file_id": f.id},` line highlighted, other lines dimmed)*

```python
f = client.files.upload(file=open("station_07.csv", "rb"))
messages=[{"role": "user", "content": [
    {"type": "text", "text": "Find any month a station exceeded design capacity."},
    {"type": "container_upload", "file_id": f.id},
]}]
```

The Files API is generally available, so there's no beta header to be sending here. Now, two lifecycle facts worth knowing here. The response includes a container.id that you can reuse across turns to keep that state alive.

<!-- diagram from video at 01:02 (response card) -->
*(on screen at 01:02, a card labeled "response")*

```json
"container": {
  "id": "container_011CPY…",
  "expires_at": "…"
}
```

<!-- diagram from video at 01:03 (the id line highlighted) -->
*(on screen at 01:03, same card, the `"id": "container_011CPY…",` line highlighted)*

```json
"container": {
  "id": "container_011CPY…",
  "expires_at": "…"
}
```

And containers go idle after a few minutes, but pass the container.id back and we restore it.

<!-- diagram from video at 01:05 (next turn card added) -->
*(on screen at 01:05, a second card labeled "next turn" beside the "response" card)*

```python
client.messages.create(
    container="container_011CPY…",
    messages=messages + [next_turn],
    ...
)
```

<!-- diagram from video at 01:07 (container= line highlighted) -->
*(on screen at 01:07, in the "next turn" card the `container="container_011CPY…",` line is highlighted, other lines dimmed; the response card keeps its `"id"` highlight)*

```python
client.messages.create(
    container="container_011CPY…",
    messages=messages + [next_turn],
    ...
)
```

<!-- diagram from video at 01:08 (idle pill) -->
```mermaid
flowchart LR
  R["response<br/>&quot;id&quot;: &quot;container_011CPY…&quot;"] ~~~ N["next turn<br/>container=&quot;container_011CPY…&quot;"]
  I["(stopwatch icon) a few minutes idle"]
  R ~~~ I
```

Files included. Check the documentation for the current windows.

<!-- diagram from video at 01:12 (docs pill) -->
```mermaid
flowchart LR
  R["response<br/>&quot;id&quot;: &quot;container_011CPY…&quot;"] ~~~ N["next turn<br/>container=&quot;container_011CPY…&quot;"]
  I["(stopwatch icon) a few minutes idle"] ~~~ D["Docs › Tool use › Code execution tool"]
  R ~~~ I
```

<!-- visual at 01:16 skipped: section card "Let's run it" -->

Now we have 12 CSVs here that are uploaded, one per pump station.

<!-- diagram from video at 01:18 (terminal: ls data/telemetry) -->
```text
((.venv) ) ➜  meridian-tools git:(video-5) ✗ ls data/telemetry
station_01.csv station_03.csv station_05.csv station_07.csv station_09.csv station_11.csv
station_02.csv station_04.csv station_06.csv station_08.csv station_10.csv station_12.csv
((.venv) ) ➜  meridian-tools git:(video-5) ✗
```

And my prompt here is: find any month in which any station's peak flow exceeded its design capacity. Report the stations, month, and by how much.

<!-- diagram from video at 01:24 (editor: code_exec_telemetry.py, lines 42–68) -->
*(on screen at 01:24, editor `code_exec_telemetry.py`, lines 42–68)*

```python
from rich.markup import escape

from meridian import CODE_EXEC_TYPE, cost_of

ROOT = Path(__file__).resolve().parent
TELEMETRY = ROOT / "data" / "telemetry"
RESULTS = ROOT / "results"

MODEL = "claude-sonnet-5"

QUESTION = ("These are monthly telemetry exports for Meridian's twelve pump "
            "stations, one CSV per station, covering 2025. Find any month in "
            "which any station's peak flow exceeded its design capacity. "
            "Report the station(s), month(s), and by how much.")

CHART_REQUEST = ("Chart station 7's monthly peak flow against its design "
                 "capacity for 2025 and save it as a PNG.")

console = Console()


# ---------------------------------------------------------------------------
# Rendering — shared by both modes so the screen looks the same either way.
# ---------------------------------------------------------------------------

def print_upload(name: str, size: int, file_id: str):
    console.print(f"  {name:<16}{size:>6,} B  -> {file_id}")
```

So let's run it.

<!-- diagram from video at 01:36 (terminal: the script is started) -->
```text
((.venv) ) ➜  meridian-tools git:(video-5) ✗ python code_exec_telemetry.py
```

So we are uploading to the Files API here, all these.

<!-- diagram from video at 01:38 (upload output) -->
```text
Uploading 12 CSVs through the Files API (GA, no beta header) ...
  station_01.csv     413 B  → file_011CyZy8JyAdAUnvQDwUVzAe
  station_02.csv     416 B  → file_011RjDTgPZbd28jsnbVqdmGn
  station_03.csv     416 B  → file_011X6fHFDekXHERLGEVYVQFu
  station_04.csv     416 B  → file_011vH8veVdFsJCFDSVU3ZdaN
  station_05.csv     416 B  → file_011MVGokdrCpXpZ3e9KMNFSQ
  station_06.csv     409 B  → file_011GnKTLDSuDo5ZsRHQnC98m
  station_07.csv     416 B  → file_011AWswqrYCrL6w7MRt2aa5A
  station_08.csv     415 B  → file_011WXstPuaZZbyYfwPiSRj5Z
  station_09.csv     416 B  → file_011bYHXgHfHHUVqKtsPHyuao
  station_10.csv     416 B  → file_011mAC8YZPSiZoKFYBba5dos
  station_11.csv     410 B  → file_011mSkHnvcouiVhU5YXmboyh
  station_12.csv     416 B  → file_0115XM5CiaNCvCRuySt87dwq
Uploaded. First id: file_011CyZy8JyAdAUnvQDwUVzAe
```

And you can see that Claude is writing pandas code right here.

<!-- diagram from video at 01:42 (turn 1: prompt, first sandbox run and its stdout) -->
```text
Turn 1 — the analysis
> These are monthly telemetry exports for Meridian's twelve pump stations, one CSV per station, covering 2025. Find any
month in which any station's peak flow exceeded its design capacity. Report the station(s), month(s), and by how much.
I'll load all twelve station files into one frame and look at the flow columns before comparing peaks against capacity.
→ sandbox runs:
   import glob
   import pandas as pd

   files = sorted(glob.glob("station_*.csv"))
   df = pd.concat([pd.read_csv(f).assign(station=f[:-4]) for f in files],
                  ignore_index=True)
   print(f"{len(files)} files → {df.shape[0]} rows x {df.shape[1]} cols")
   flow_cols = ["avg_flow_lps", "peak_flow_lps", "design_capacity_lps"]
   print(df[flow_cols].describe().round(1))
   stdout:
   12 files → 144 rows x 6 cols
          avg_flow_lps  peak_flow_lps  design_capacity_lps
   count         144.0          144.0                144.0
   mean          190.8          302.7                430.0
   std            73.5          111.7                136.2
   min            84.9          126.8                240.0
   25%           130.3          205.8                280.0
   50%           190.2          303.2                450.0
   75%           244.1          379.8                545.0
   max           456.7          646.5                600.0
```

It runs it in the sandbox. It sees the intermediate output, refines it, runs it again.

<!-- diagram from video at 01:47 (second sandbox run) -->
```text
→ sandbox runs:
   df["utilization"] = df["peak_flow_lps"] / df["design_capacity_lps"]

   by_station = (df.groupby("station")
                 .agg(design_capacity=("design_capacity_lps", "first"),
                      max_peak=("peak_flow_lps", "max"),
                      peak_util=("utilization", "max"))
                 .sort_values("peak_util", ascending=False))
   print(by_station.round(3).to_string())

   over = df[df["peak_flow_lps"] > df["design_capacity_lps"]].copy()
   over["excess_lps"] = (over["peak_flow_lps"]
                         - over["design_capacity_lps"]).round(1)
   over["pct_over"] = ((over["utilization"] - 1) * 100).round(1)
   print(f"\nmonths over design capacity: {len(over)}")
   print(over[["station", "month", "peak_flow_lps", "design_capacity_lps",
               "excess_lps", "pct_over"]].to_string(index=False))
```

<!-- diagram from video at 01:49 (its stdout) -->
```text
   stdout:
              design_capacity  max_peak  peak_util
   station
   station_07              600     646.5      1.078
   station_01              280     257.6      0.920
   station_03              540     496.8      0.920
   station_04              380     349.6      0.920
   station_05              560     515.2      0.920
   station_06              240     220.8      0.920
   station_12              420     383.6      0.913
   station_08              280     246.8      0.881
   station_02              600     523.2      0.872
   station_09              480     417.9      0.871
   station_10              540     462.5      0.856
   station_11              240     200.4      0.835

   months over design capacity: 2
      station   month  peak_flow_lps  design_capacity_lps  excess_lps  pct_over
   station_07 2025-04          638.4                  600        38.4       6.4
   station_07 2025-05          646.5                  600        46.5       7.7
```

And then we can see right here, it's going to emit a chart.

<!-- diagram from video at 01:52 (turn 1 answer, run summary, turn 2 prompt) -->
```text
Station 7 exceeded its 600 L/s design capacity twice in 2025: April at 638.4 L/s (+38.4 L/s, 6.4% over); May at 646.5
L/s (+46.5 L/s, 7.7% over). The other 11 stations stayed at or below 92% of capacity all year. The exceedances fall in
consecutive spring months, which points to seasonal runoff rather than a year-round capacity shortfall.

container.id: container_011y65WM2Q8eb6UpNbBFP7yK
context window saw the question, the code and 1,483 chars of stdout — the 4,975 bytes of CSV stayed in the sandbox
tokens: 429 in / 378 out  ·  cost: $0.0046

Turn 2 — same container, state intact
> Chart station 7's monthly peak flow against its design capacity for 2025 and save it as a PNG.
```

<!-- diagram from video at 01:54 (turn 2 sandbox run, first lines) -->
```text
→ sandbox runs:
   import matplotlib
   matplotlib.use("Agg")
   import matplotlib.pyplot as plt

   s7 = df[df["station"] == "station_07"].sort_values("month")
   s7 = s7.reset_index(drop=True)
   cap = s7["design_capacity_lps"].iloc[0]
   over7 = s7[s7["peak_flow_lps"] > cap]
   x = range(len(s7))
```

We have matplotlib right there.

<!-- diagram from video at 01:58 (end of the run; home-directory path redacted) -->
```text
   stdout:
   saved /tmp/outputs/station_07_peak_vs_capacity_2025.png
   2 of 12 months over capacity; peak 646.5 L/s vs design 600 L/s
Saved the chart as station_07_peak_vs_capacity_2025.png: twelve monthly peak-flow points with the design capacity as a
dashed line — April and May sit above the 600 L/s line and are circled in red.

container.id (reused): container_011y65WM2Q8eb6UpNbBFP7yK
saved: /Users/[user]/Videos/tooluse201/meridian-tools/results/station_07_peak_vs_capacity_2025.png
tokens: 861 in / 419 out  ·  cost: $0.0059
((.venv) ) ➜  meridian-tools git:(video-5) ✗
```

And look at this. We have a little chart made by matplotlib.

<!-- diagram from video at 02:00 (chart preview window) -->
*(on screen at 02:00, an image preview window "station_07_peak_vs_capacity_2025.png" with the button "Open with Preview" over the terminal)*

| Chart element | On screen |
| --- | --- |
| Title | Station 07 — Monthly Peak Flow vs. Design Capacity (2025) |
| Legend | Peak Flow (L/s) · Design Capacity (600 L/s) |
| Axes | Flow (L/s), 350–650 · Month, 2025-01 … 2025-12 |
| Points above the dashed line | 2025-04 and 2025-05, circled in red, labeled "+38.4" and "+46.5", area above 600 shaded red |

Anything Claude writes to its output folder comes back as a file ID in the tool result. And my script downloads it with the Files API.

<!-- on-screen at 02:14 -->
*(on screen at 02:14, zoomed in on the end of the run)*

> saved /tmp/outputs/station_07_peak_vs_capacity_2025.png
> 2 of 12 months over capacity; peak 646.5 L/s vs design 600 L/s
> Saved the chart as station_07_peak_vs_capacity_2025.png: twelve monthly peak-flow points with the design capacity as a dashed line — April and May sit above the 600 L/s line and are circled in red.
> container.id (reused): container_011y65WM2Q8eb6UpNbBFP7yK
> tokens: 861 in / 419 out  ·  cost: $0.0059

Now, the important part is that none of these intermediate dataframes even entered my prompt as JSON blobs.

<!-- diagram from video at 02:16 (rest of turn 2's sandbox code, zoomed out) -->
```text
   fig, ax = plt.subplots(figsize=(11, 6))
   ax.plot(x, s7["peak_flow_lps"], marker="o", color="tab:blue", lw=2,
           label="Peak Flow (L/s)")
   ax.axhline(cap, color="tab:red", ls="--", lw=2,
              label=f"Design Capacity ({cap:g} L/s)")
   ax.fill_between(x, cap, s7["peak_flow_lps"], where=s7["peak_flow_lps"] > cap,
                   color="tab:red", alpha=0.15, interpolate=True)
   ax.scatter(over7.index, over7["peak_flow_lps"], s=160, facecolors="none",
              edgecolors="red", lw=2, zorder=3)
   for i, r in over7.iterrows():
       ax.annotate(f"+{r['peak_flow_lps'] - cap:.1f}", (i, r["peak_flow_lps"]),
                   textcoords="offset points", xytext=(0, 10), ha="center",
                   color="red", fontweight="bold")
   ax.set_title("Station 07 — Monthly Peak Flow vs. Design Capacity (2025)")
   ax.set_xlabel("Month")
   ax.set_ylabel("Flow (L/s)")
   ax.set_xticks(list(x), s7["month"], rotation=45, ha="right")
   ax.grid(alpha=0.3)
   ax.legend(loc="upper left")
   fig.tight_layout()
   out = "/tmp/outputs/station_07_peak_vs_capacity_2025.png"
   fig.savefig(out, dpi=150)
   print(f"saved {out}")
   print(f"{len(over7)} of {len(s7)} months over capacity; "
         f"peak {s7['peak_flow_lps'].max():.1f} L/s vs design {cap:g} L/s")
```

The model saw its own output inside of the sandbox, my context carries the question the code and what it printed, and not the raw CSV rows.

And so the answer comes back as station 7 twice, both in spring runoff months with the chart attached.

<!-- diagram from video at 02:30 (chart preview window again) -->
*(on screen at 02:30, the chart preview window again over the zoomed-out terminal, same chart as at 02:00: "Station 07 — Monthly Peak Flow vs. Design Capacity (2025)", the 2025-04 and 2025-05 points circled and labeled "+38.4" and "+46.5")*

<!-- visual at 02:36 skipped: section card "Model fit" -->

As of this video, Haiku accepts the newer tool types, but that Python state doesn't carry between turns.

<!-- diagram from video at 02:41 (model chips) -->
| claude-haiku-4-5 | claude-sonnet-5 | claude-opus-5 |
| --- | --- | --- |

<!-- diagram from video at 02:43 (first row) -->
| | claude-haiku-4-5 | claude-sonnet-5 | claude-opus-5 |
| --- | --- | --- | --- |
| Accepts the newer tool types | ✓ | ✓ | ✓ |

<!-- diagram from video at 02:45 (second row) -->
| | claude-haiku-4-5 | claude-sonnet-5 | claude-opus-5 |
| --- | --- | --- | --- |
| Accepts the newer tool types | ✓ | ✓ | ✓ |
| Full programmatic calling and REPL | ✕ | ✓ | ✓ |

So prefer Sonnet or Opus for this pattern and check the documentation for the current model list as things change really fast.

<!-- diagram from video at 02:48 (green pill under the table) -->
*(on screen at 02:48, the same table with a green pill under it: "Prefer Sonnet or Opus for this pattern")*

| | claude-haiku-4-5 | claude-sonnet-5 | claude-opus-5 |
| --- | --- | --- | --- |
| Accepts the newer tool types | ✓ | ✓ | ✓ |
| Full programmatic calling and REPL | ✕ | ✓ | ✓ |

<!-- diagram from video at 02:50 (docs pill added) -->
*(on screen at 02:50, the same table and green pill, plus an orange docs pill: "Docs › Tool use › Code execution tool")*

| | claude-haiku-4-5 | claude-sonnet-5 | claude-opus-5 |
| --- | --- | --- | --- |
| Accepts the newer tool types | ✓ | ✓ | ✓ |
| Full programmatic calling and REPL | ✕ | ✓ | ✓ |

Code execution gives Claude a sandbox with Python, Bash, and your uploaded files.

<!-- diagram from video at 02:57 (recap card 1) -->
```mermaid
flowchart LR
  C1["(box icon) A sandbox with Python, Bash, and your files"]
```

State lives in the container, so reuse the container ID across turns.

<!-- diagram from video at 03:02 (recap card 2) -->
```mermaid
flowchart LR
  C1["(box icon) A sandbox with Python, Bash, and your files"] ~~~ C2["(table icon) State lives in the container<br/>container.id"]
```

Intermediate work stays in the sandbox instead of flooding your context, and pull the current type strings from the tool reference, not from this video.

<!-- diagram from video at 03:07 (recap card 3) -->
```mermaid
flowchart LR
  C1["(box icon) A sandbox with Python, Bash, and your files"] ~~~ C2["(table icon) State lives in the container<br/>container.id"] ~~~ C3["(list icon) Intermediate work stays out of your context"]
```

Stop asking the model to be a calculator.

<!-- diagram from video at 03:15 (spark icon) -->
```mermaid
flowchart LR
  S["(Claude spark icon)"]
```

Hand it one instead.

<!-- diagram from video at 03:17 (spark icon and code chip) -->
```mermaid
flowchart LR
  S["(Claude spark icon)"] ~~~ C["(terminal-prompt icon) code"]
```

<!-- visual at 03:19 skipped: end card "claude.com/courses" with the mascot -->

**Summary:** Code execution lets Claude write Python, run it on Anthropic's side, and answer from what it prints.

> **Update:** The demo in this video was recorded in September 2026. It ran on Claude Sonnet 5 (`claude-sonnet-5`). Results may differ on newer models.

Some questions need math across many files. That's a job for code.

Take Meridian, a fictional engineering consultancy. It has 12 CSV files, one for each pump station, and each file holds a year of flow readings. It wants to know whether any station ever went over its design capacity, and if so, when.

Code execution is how Claude does that job. **Claude gets a container where it can run the Python it writes and answer from what the code prints.**

### Add the tool to your request

Code execution is a server tool, a tool that runs on Anthropic's infrastructure. You write no handler for it, and your code sends back no `tool_result`.

**Adding code execution takes one entry in your `tools` list.** The date at the end of the entry's `type` is the tool's version, and Meridian uses `code_execution_20260120`. The current versions are [listed in the Tool reference](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference#anthropic-provided-tools), so copy the `type` value from there.

Meridian keeps the list in a constant named `TOOLS`, and its request passes it as `tools=TOOLS`:

```python
TOOLS = [{"type": "code_execution_20260120", "name": "code_execution"}]
```

As of October 2026, [code execution](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool#availability-feature-support) runs on the Claude API, Claude Platform on AWS, the Claude models on Google Cloud that Anthropic manages, and Microsoft Foundry deployments hosted on Anthropic.

### Put your files in the container

Claude's code runs in a container on Anthropic's side. Your files are still on your machine, so the container doesn't have them yet. Meridian's program gets them into the container in two steps:

1. Upload each file with the [Files API](https://platform.claude.com/docs/en/build-with-claude/files), which gives you back a file ID.
2. Put that file ID in your message, in a `container_upload` block.

**Meridian's program adds one `container_upload` block for each file, in the same message as its question.** The files are then loaded onto the container, where Claude's code can open them.

### Read Claude's answer

**Your code sends one request and usually gets back the finished answer.**

The API can pause a long-running turn and return a `stop_reason` of `pause_turn`. When it does, send the response's content back as an assistant message, with the same `tools`, and Claude continues.

Claude's answer for Meridian is that Station 7 went over its design capacity of 600 L/s twice, in April and May 2025. In the response, the answer comes after the commands Claude ran.

### Put the program together

Meridian's program below adds the tool, puts the files in the container, and reads the answer. In the program, `paths` holds the 12 CSV files as `pathlib.Path` objects, and `QUESTION` holds Meridian's question.

Exercise: given a sample Python program using Claude's code execution tool, match each described job to the line that does it. A wrong pick gets a hint, and the right line gets a short note on that step.

Select the line of the program that does this job.

Job 1 of 5

You want Claude's code to be able to open each file you uploaded.

```python
TOOLS = [{"type": "code_execution_20260120", "name": "code_execution"}]

content = []
for path in paths:
    uploaded = client.files.upload(file=path)
    content.append({"type": "container_upload", "file_id": uploaded.id})
content.append({"type": "text", "text": QUESTION})
messages = [{"role": "user", "content": content}]

resp = client.messages.create(
    model="claude-sonnet-5", max_tokens=8000,
    tools=TOOLS, messages=messages,
)
print("".join(b.text for b in resp.content if b.type == "text"))
```

Next job

Start over

*(interactive: all states captured from the page)*

#### Job 1 of 5 — any other line

Wrong line.

Each file ID goes in its own block in the message.

#### Job 1 of 5 — the right line: `content.append({"type": "container_upload", "file_id": uploaded.id})`

Right line.

Name each file

Each file ID goes into its own container_upload block.

#### Job 2 of 5

A newer version of the tool is out, and you want the program to use it.

#### Job 2 of 5 — any other line

Wrong line.

The version is the date at the end of the tool's type.

#### Job 2 of 5 — the right line: `TOOLS = [{"type": "code_execution_20260120", "name": "code_execution"}]`

Right line.

Add the tool

TOOLS holds the one entry, and the request sends it. The date at the end of its type is the tool's version.

#### Job 3 of 5

You want to show Claude's finished answer, not the commands it ran on the way.

#### Job 3 of 5 — any other line

Wrong line.

In the response, the answer comes after the commands Claude ran.

#### Job 3 of 5 — the right line: `print("".join(b.text for b in resp.content if b.type == "text"))`

Right line.

Read the answer

This request usually gets back the finished answer, which comes after the commands Claude ran.

#### Job 4 of 5

You want to send each CSV file on your machine to Anthropic and get back an ID for it.

#### Job 4 of 5 — any other line

Wrong line.

The Files API takes the file and gives you back a file ID.

#### Job 4 of 5 — the right line: `uploaded = client.files.upload(file=path)`

Right line.

Upload each file

Each upload returns a file ID.

#### Job 5 of 5

You want Claude to see what Meridian is asking in the same message as the files.

#### Job 5 of 5 — any other line

Wrong line.

Meridian's program adds the question as a text block after the files.

#### Job 5 of 5 — the right line: `content.append({"type": "text", "text": QUESTION})`

Right line.

Add the question

Meridian's program adds the question last, in the same message.

### Key takeaways

- Code execution is a server tool. You add one entry to `tools`, and Claude's code runs in a container on Anthropic's side.
- You upload each file with the Files API, then put its file ID in a `container_upload` block.
