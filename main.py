"""Qualify synthetic startup programme applications with transparent rules."""
from dataclasses import dataclass

REQUIRED=("company","sector","stage","cloud_need","team_size","country")

@dataclass(frozen=True)
class Application:
    company:str; sector:str; stage:str; cloud_need:str; team_size:int; country:str; ai_workload:bool=False; credits_requested:int=0

def missing_fields(app):
    values={"company":app.company,"sector":app.sector,"stage":app.stage,"cloud_need":app.cloud_need,"team_size":app.team_size,"country":app.country}
    return [f for f in REQUIRED if not values.get(f)]

def score(app):
    points=0; reasons=[]
    if app.stage in ("pre-seed","seed","series-a"): points+=25; reasons.append("eligible stage")
    if app.cloud_need in ("compute","gpu","storage","kubernetes","ai"): points+=30; reasons.append("clear cloud need")
    if app.ai_workload: points+=15; reasons.append("ai workload")
    if 2<=app.team_size<=50: points+=15; reasons.append("team size in range")
    if 0<app.credits_requested<=100000: points+=15; reasons.append("credit request in range")
    return points,reasons

def qualify(app):
    missing=missing_fields(app)
    points,reasons=score(app)
    if missing: decision="request information"
    elif points>=70: decision="admit for review"
    elif points>=45: decision="manual review"
    else: decision="guide to resources"
    return {"company":app.company,"score":points,"decision":decision,"missing":missing,"reasons":reasons}

def sample():
    return [Application("Alpha AI","health","seed","gpu",8,"France",True,50000),
            Application("Beta Shop","retail","seed","compute",5,"France",False,10000),
            Application("Gamma","fintech","","",0,"",False,0)]

def main():
    for app in sample():
        r=qualify(app)
        print(f"{r['company']}: score={r['score']} decision={r['decision']} missing={','.join(r['missing']) or 'none'} reasons={'; '.join(r['reasons'])}")
if __name__=="__main__": main()
