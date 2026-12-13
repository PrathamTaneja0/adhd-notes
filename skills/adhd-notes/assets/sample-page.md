This is the reference page: the approved markup of one unit page with one must-know topic. Match its look, not its topic.
IMAGE_SOURCE stands for an uploaded picture: in a real page it is the source the upload returned.

📝 Written from general knowledge, no slides given.

<toggle heading="h2">
📑 Index

<table-of-contents />
</toggle>

<h2 color="blue">
🗺️ The whole unit on one screen
</h2>

<image source="IMAGE_SOURCE">CPU scheduling at a glance</image>

---

<h2 color="blue">
⏱️ Round Robin 🔥
</h2>

<callout icon="🧠" color="blue_bg">
<b>TL;DR:</b> everyone gets the CPU for a short fixed turn, then goes to the back of the line. Nobody starves.
</callout>

One charger, three dying phones 🔋 Each phone gets 2 minutes on the charger, then it's the next one's turn. Not full yet? Back of the line. <span color="pink">Nobody hogs it, nobody dies waiting.</span>

Same idea, different room 🎤 Group presentation, five speakers, 2 minutes each. Time's up? The mic moves on, and you finish when it comes back round.

<b>Exam-ready definition:</b> <b><span color="yellow">Round Robin</span></b> is a <b><span color="yellow">preemptive</span></b> scheduling algorithm in which each process gets the CPU for a fixed <b><span color="yellow">time quantum</span></b> in turn. A process that is not finished goes to the back of the ready queue.

<h3 color="blue">
🧮 Worked example
</h3>

Three processes arrive at time 0. Time quantum = 2.

| Process | CPU time needed (burst) |
| --- | --- |
| P1 | 5 |
| P2 | 3 |
| P3 | 1 |

<image source="IMAGE_SOURCE">Time chart: who runs when</image>

$$
\text{Turnaround time} = \text{Completion time} - \text{Arrival time}
$$

$$
\text{Waiting time} = \text{Turnaround time} - \text{Burst time}
$$

- <b>Completion time:</b> the clock time when the process finishes
- <b>Arrival time:</b> when it joined the queue (0 for all three here)
- <b>Burst time:</b> the total CPU time it needs

| Process | Finishes at | Turnaround | Waiting |
| --- | --- | --- | --- |
| P1 | 9 | 9 − 0 = 9 | 9 − 5 = 4 |
| P2 | 8 | 8 − 0 = 8 | 8 − 3 = 5 |
| P3 | 5 | 5 − 0 = 5 | 5 − 1 = 4 |

<span color="green">Average waiting time = (4 + 5 + 4) ÷ 3 = 4.33</span>

<h3 color="blue">
🎚️ Picking the time quantum
</h3>

- Quantum too big → <span color="green">it turns into plain FCFS</span>
- Quantum too small → <span color="green">the CPU spends its life switching instead of working</span>

💡 <b>Remember it:</b> <span color="pink">Big slice = boring queue. Tiny slice = all switching, no work.</span>

<callout icon="🚨" color="red_bg">
<b>Exam alert:</b> draw the time chart first, then calculate. State the quantum, and write that Round Robin is <b>preemptive</b> and <b>starvation-free</b>.
</callout>

<toggle>
❓ Quantum = 100 and every burst is under 10. Which algorithm does Round Robin behave like?

<b>FCFS.</b> Nobody ever uses up the slice, so nobody gets cut off.
</toggle>

<toggle>
❓ A process still needs 3 units when its quantum ends. Where does it go?

<b>To the back of the ready queue.</b> It gets another turn after everyone else has had theirs.
</toggle>

<callout icon="https://fonts.gstatic.com/s/e/notoemoji/latest/1f389/512.gif">
<b>Round Robin: done.</b> Take five.
</callout>
