---
feature: AI availability assistant
date: 2026-05-26
---

# Personas and journey — AI availability assistant

## Persona 1 — the wasted-trip avoider
- **Goal:** pick up an item today without risking a drive to a store that doesn't really have it.
- **Friction:** doesn't trust the website's "in stock" label after being burned before.
- **Current workaround:** phones the store to ask someone to physically check the shelf, waits on hold.

## Persona 2 — the deadline gift-buyer
- **Goal:** get a specific item in hand before a deadline (a birthday tonight), no time for a second trip.
- **Friction:** can't tell whether "available" means one display unit or real collectable stock.
- **Current workaround:** reserves at two stores "to be safe" and cancels one, which clogs the pickup desk.

## Journey — wasted-trip avoider (trigger → outcome)
```mermaid
journey
    title Wasted-trip avoider - reserve and collect
    section Decide
      Finds the item online and wants it today: 4: Shopper
      Sees stock at 3 nearby stores but cannot tell if it is current: 1: Shopper
    section Act
      Picks a store and reserves the item: 3: Shopper
      Drives over and either collects it or finds it is not there: 2: Shopper
```
*Emotional low point: step 2 — the shopper can't tell if "in stock" is real now or a stale sync.*

## Top three unmet needs
1. Know the stock figure is **real now**, not a stale sync, before reserving.
2. See an **honest confidence level** when stock is uncertain, instead of a flat "in stock".
3. Get pointed to the **nearest store with confirmed stock** rather than guessing.
