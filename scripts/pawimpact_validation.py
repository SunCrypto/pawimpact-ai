"""Audit packaged image labels and replay simulated offers in display order."""
import json
from pathlib import Path
from random import Random
from statistics import mean

labels={"maple":"dog","olive":"cat","juniper":"cat","sunny":"dog","bean":"dog"}


def run(predictions):
    verified=[k for k in labels if predictions[k]["species"]==labels[k]]
    stats=[]
    for seed in range(500):
        rng=Random(seed)
        start={k:rng.randrange(0,16)*5 for k in labels}
        gifts=[(rng.choice(["any","dog","cat"]),rng.choice([5,15,30])) for _ in range(18)]
        def simulate(policy):
            balances=start.copy()
            for cause,value in gifts:
                trial=balances.copy()
                step=5 if policy=="pool" else value
                for _ in range(value//step):
                    pool=[k for k in verified if trial[k]+step<=100 and cause in ("any",labels[k])]
                    if not pool:
                        break
                    k=pool[0] if policy=="first" else min(pool,key=trial.get)
                    trial[k]+=step
                else:
                    balances=trial
            assert max(balances.values())<=100
            return min(balances.values()),sum(balances.values())-sum(start.values())
        stats.append(simulate("need")+simulate("first")+simulate("pool"))
    names=["need_min","need_allocated","first_min","first_allocated","pool_min","pool_allocated"]
    return dict(correct=len(verified),photos=len(labels),seconds=sum(x["seconds"] for x in predictions.values()),
                sessions=len(stats),means=dict(zip(names,map(mean,zip(*stats)))))


if __name__=="__main__":
    import hashlib
    root=Path(__file__).resolve().parents[1]/"deliverables/pawimpact-v2"
    predictions=json.loads((root/"vision.js").read_text().split("=",1)[1].strip().rstrip(";"))
    for k in labels:
        if hashlib.sha256((root/(k+".webp")).read_bytes()).hexdigest()!=predictions[k]["sha256"]:
            raise ValueError("changed portrait")
    print(json.dumps(run(predictions),indent=2))
