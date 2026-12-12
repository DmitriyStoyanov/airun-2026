# Canvas: order-level pickup-failure predictor (use case #6)
Source: [raw/05-canvas.md](../raw/05-canvas.md)

- Value: in N pilot stores cut counter cancellations to at most 70% of baseline by day 90, matched control stores. 7% to ~4.9%. N=20 is an [assumption].
- Solution: score each click & collect order at order time and 4h before the slot. Top 10% get a store confirm-or-hold task. One action only.
- Assumption 1: data exists, >=60% of 200 sampled cancellations stock-driven. Stop below that.
- Assumption 2: top 10% by score holds >=35% of cancellations (lift 3.5). Stop if lift < 2.
- Assumption 3: >=70% of tasks done within 2h, <=5 tasks/day/store. Stop if completion < 50%. Weakest cell.
- Out of scope: #2, #8, #3. A vendor #1 can feed the model later.
- Unknown: whether stores have any channel to receive tasks.
Links: [[roi-pickup-failure-predictor]], [[deck-and-pre-mortem]], [[use-cases]]
