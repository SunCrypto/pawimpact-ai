# PawImpact AI | Small gifts, soft landings

A foster volunteer needs a blanket for Sunny. A donor has RM 30 and no particular pet in mind. Who should get the gift, and how can the donor check before confirming?

PawImpact turns a short foster note into a draft appeal and lets the donor choose between a named home and an optional split across underfunded homes. All five animals, portraits, balances, gifts and receipts in this demonstration are fictional. No funds were raised, charged or disbursed.

## Try it in a fresh browser

1. In the campaign studio, choose Sunny and type “Our puppy needs a warm blanket for cold nights.” Review the suggested bedding category and apply it. Check the resulting appeal, save the draft on this device and try a targeted RM 15 gift.
2. Choose any pet and RM 30. Turn on sharing. Before confirming, compare the colored increments with the balances. Juniper starts at RM 10 and Olive at RM 25. The split gives Juniper RM 20 and Olive RM 10, bringing them to RM 30 and RM 35.
3. Try “Can you pay the vet?” The model defers. A volunteer can still set a category manually. Filter for cats, save a favorite or reset the simulated fund.

A visitor who comes for an animal profile can see a specific need, check a small gift against the remaining goal and decide whether to spread it. We never switch a targeted gift to another animal. If an offer will not fit in full, it is declined. Confirmation updates this browser only.

## What the model decides

A volunteer can write in ordinary English instead of first learning a taxonomy. An on-device classifier trained on 48 hand-authored examples ranks meals, bedding and play using smoothed word likelihoods. It ignores repeated terms and defers when no known words match or the two best log scores are less than 0.55 apart. The margin is a heuristic. The model proposes a category. A template uses the selected category, species and current shortfall to draft the appeal. A human reviews the choice.

We separately ran Qwen2.5-VL 7B locally on synthetic portraits. A cached species mismatch blocks that home from matching. All five labels agreed with the intended species. A thumbnail check also got a blank control right. This tiny check cannot establish safety on real shelter photos or verify ownership.

The notebook rebuilds the text model, replays the image results and simulates gifts without network access. On 40 separate authored test notes, including 10 for manual review, the model made 35 correct decisions against 10 for always choosing meals. Of 27 suggestions, 26 were correct. It deferred on 13 notes, including four useful requests such as “They need a snack”. It misread “Food and bedding” as meals. Similar wording across our train and test examples may inflate accuracy. Before use with shelters we would evaluate notes from unseen organizations, include Malay and mixed-language requests, and measure correction rates and drafting time.

## Does splitting help?

Each home has an RM 100 goal. For unrestricted or species-filtered gifts we select the least funded eligible home that can accept the offer. Splitting repeats that choice in RM 5 steps, breaking ties in display order. The full allocation is shown before confirmation.

We replayed the same 18 offers for each policy in 500 simulated sessions. Starting balances ranged from RM 0 to RM 75. Gift sizes were RM 5, 15 or 30. Preferences were any pet, dog or cat. Each option was equally likely.

| Policy | Mean allocated per session | Mean ending balance of the least funded home |
| --- | ---: | ---: |
| First eligible in list | RM 252.68 | RM 64.02 |
| Least funded, one home | RM 244.12 | RM 77.57 |
| Least funded, split | RM 263.50 | RM 85.63 |

Sending whole gifts to the least funded home improved the floor but sometimes left no room for a later large gift. Splitting recovered RM 19.38 per session versus that policy, with a paired Monte Carlo standard error of RM 0.92. The floor rose by RM 8.06. These results measure capacity under synthetic demand. They cannot tell us whether people will donate.

## How a shelter could receive funds

In a pilot a verified shelter would sponsor the campaigns and nominate its own payment account. The visitor would pay the shelter through hosted checkout. A split would earmark portions within that shelter’s ledger. The shelter would receive settlement directly and confirm how it spent the money. PawImpact would take no share. No sponsor or payment system is connected today.

Before enabling payments we would review beneficiary identity and campaign evidence, enforce goals on the server, expire reservations, verify signed payment events, deduplicate by transaction ID, reconcile settlements and reverse refunded allocations. Browser state cannot prove receipt. Our pilot would compare a single-home checkout with optional splitting, measuring completed net settlements per visitor, abandonment, refunds and allocation fairness.

## Monthly economics per 1,000 active visitors

If 3% give RM 15 once, gross gifts would be RM 450. Budget RM 10 for static hosting. Text inference runs in the browser. For 100 new thumbnails, averaging 4.267 seconds across six checks and assuming 400 W at RM 0.60/kWh, incremental inference electricity is under RM 0.01. With an illustrative 3% processing fee the balance would be about RM 426.50. At 1% and 5% conversion it would be approximately RM 135.50 and RM 717.50. These assumptions exclude staff, idle hardware, compliance, support and refunds. Neither conversion nor provider pricing has been verified.

Portraits were generated locally with Stable Diffusion 1.5. We used AI assistance for engineering and synthetic narration. The demo uses no live PetFinder listings, private donor information or paid inference services.
